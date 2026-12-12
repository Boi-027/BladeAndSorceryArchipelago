using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using Archipelago.MultiClient.Net;
using Archipelago.MultiClient.Net.Enums;
using Archipelago.MultiClient.Net.Helpers;
using Archipelago.MultiClient.Net.Models;
using Archipelago.MultiClient.Net.Packets;
using HarmonyLib;
using Newtonsoft.Json;
using ThunderRoad;
using UnityEngine;

namespace BASArchipelago
{
    /// <summary>
    /// Main Archipelago mod entry point. Loaded by ThunderRoad's mod system.
    /// </summary>
    public class ArchipelagoMod : ThunderScript
    {
        public static ArchipelagoMod Instance { get; private set; }

        // Harmony
        static Harmony _harmony;

        // Connection
        public static ArchipelagoSession Session { get; private set; }
        public static bool Connected => Session?.Socket?.Connected == true;

        // State
        public static HashSet<string> UnlockedWeapons { get; private set; } = new();
        public static HashSet<string> UnlockedSpells { get; private set; } = new();
        public static HashSet<string> UnlockedSkills { get; private set; } = new();
        public static HashSet<string> UnlockedLevels { get; private set; } = new();
        public static HashSet<string> UnlockedCrystals { get; private set; } = new();
        public static HashSet<long> CheckedLocations { get; private set; } = new();
        public static int TotalKills { get; set; }
        public static Dictionary<string, int> SurvivalWaves { get; private set; } = new();

        // Config
        static string _configPath;
        static ArchipelagoConfig _config;

        public override void ScriptLoaded(ModManager.ModData modData)
        {
            base.ScriptLoaded(modData);
            Instance = this;
            _configPath = Path.Combine(modData.fullPath, "archipelago_config.json");
            LoadConfig();

            // Apply Harmony patches
            _harmony = new Harmony("com.archipelago.bladeandsorcery");
            _harmony.PatchAll(typeof(ArchipelagoMod).Assembly);
            Debug.Log("[Archipelago] Harmony patches applied.");

            Debug.Log("[Archipelago] Mod loaded. Use the book or config to connect.");

            // Hook into game events
            EventManager.onCreatureKill += OnCreatureKill;
            EventManager.onLevelLoad += OnLevelLoad;
        }

        public override void ScriptDisable()
        {
            EventManager.onCreatureKill -= OnCreatureKill;
            EventManager.onLevelLoad -= OnLevelLoad;
            _harmony?.UnpatchSelf();
            Disconnect();
            base.ScriptDisable();
        }

        // ── Connection ──────────────────────────────────────────────────────

        public static void Connect()
        {
            if (Connected) return;
            if (_config == null || string.IsNullOrEmpty(_config.Server))
            {
                Debug.LogWarning("[Archipelago] No config. Set server/slot in archipelago_config.json");
                return;
            }

            try
            {
                Session = ArchipelagoSessionFactory.CreateSession(_config.Server, _config.Port);
                var result = Session.TryConnectAndLogin(
                    "Blade and Sorcery",
                    _config.SlotName,
                    ItemsHandlingFlags.AllItems,
                    password: _config.Password
                );

                if (!result.Successful)
                {
                    Debug.LogError($"[Archipelago] Connection failed: {string.Join(", ", ((LoginFailure)result).Errors)}");
                    Session = null;
                    return;
                }

                Debug.Log($"[Archipelago] Connected to {_config.Server} as {_config.SlotName}");

                // Listen for items
                Session.Items.ItemReceived += OnItemReceived;

                // Sync already-received items
                foreach (var item in Session.Items.AllItemsReceived)
                    ApplyItem(item);

                // Sync checked locations
                foreach (var loc in Session.Locations.AllLocationsChecked)
                    CheckedLocations.Add(loc);
            }
            catch (Exception ex)
            {
                Debug.LogError($"[Archipelago] Connection error: {ex.Message}");
                Session = null;
            }
        }

        public static void Disconnect()
        {
            if (Session != null)
            {
                Session.Socket.DisconnectAsync();
                Session = null;
                Debug.Log("[Archipelago] Disconnected.");
            }
        }

        // ── Item Handling ───────────────────────────────────────────────────

        static void OnItemReceived(IReceivedItemsHelper helper)
        {
            var item = helper.DequeueItem();
            ApplyItem(item);
        }

        static void ApplyItem(ItemInfo item)
        {
            string itemName = item.ItemName;
            Debug.Log($"[Archipelago] Received: {itemName}");

            if (itemName.StartsWith("Level: "))
            {
                UnlockedLevels.Add(itemName.Substring(7));
                ShowNotification($"Level Unlocked: {itemName.Substring(7)}");
            }
            else if (itemName.StartsWith("Skill: "))
            {
                UnlockedSkills.Add(itemName.Substring(7));
                ShowNotification($"Skill Unlocked: {itemName.Substring(7)}");
            }
            else if (itemName.EndsWith(" Spell"))
            {
                UnlockedSpells.Add(itemName);
                ShowNotification($"Spell Unlocked: {itemName}");
            }
            else if (itemName.StartsWith("Progressive "))
            {
                UnlockedSpells.Add(itemName);
                ShowNotification($"Spell Upgraded: {itemName}");
            }
            else if (itemName.Contains("Crystal"))
            {
                UnlockedCrystals.Add(itemName);
                ShowNotification($"Crystal Found: {itemName}");
            }
            else if (itemName.Contains("Trap"))
            {
                ApplyTrap(itemName);
            }
            else if (itemName == "Crystal Convergence")
            {
                ShowNotification("VICTORY! Crystal Convergence achieved!");
            }
            else
            {
                // Weapon or other item
                UnlockedWeapons.Add(itemName);
                ShowNotification($"Item Received: {itemName}");
            }

            SaveState();
        }

        static void ApplyTrap(string trapName)
        {
            switch (trapName)
            {
                case "Enemy Ambush Trap":
                    ShowNotification("TRAP: Enemy Ambush!", true);
                    SpawnAmbush();
                    break;
                case "Weapon Break Trap":
                    ShowNotification("TRAP: Weapon Break!", true);
                    BreakHeldWeapon();
                    break;
                case "Gravity Reversal Trap":
                    ShowNotification("TRAP: Gravity Reversed!", true);
                    ReverseGravity();
                    break;
                case "Disarm Trap":
                    ShowNotification("TRAP: Disarmed!", true);
                    DisarmPlayer();
                    break;
                case "Slow Motion Trap":
                    ShowNotification("TRAP: Slow Motion!", true);
                    ApplySlowMotion();
                    break;
            }
        }

        // ── Trap Effects ────────────────────────────────────────────────────

        static void SpawnAmbush()
        {
            // Spawn 3 enemies near the player
            if (Player.currentCreature == null) return;
            var pos = Player.currentCreature.transform.position;
            for (int i = 0; i < 3; i++)
            {
                var offset = UnityEngine.Random.insideUnitSphere * 5f;
                offset.y = 0;
                var spawnPos = pos + offset;
                GameManager.local?.StartCoroutine(SpawnEnemyAt(spawnPos));
            }
        }

        static IEnumerator SpawnEnemyAt(Vector3 position)
        {
            var creatureData = Catalog.GetData<CreatureData>("HumanMale");
            if (creatureData == null) yield break;
            creatureData.SpawnAsync(position, 0f);
            yield break;
        }

        static void BreakHeldWeapon()
        {
            if (Player.currentCreature == null) return;
            var held = Player.currentCreature.handRight?.grabbedHandle?.item;
            if (held != null)
            {
                held.Despawn();
            }
        }

        static void ReverseGravity()
        {
            if (Player.currentCreature == null) return;
            var pb = Player.currentCreature.locomotion?.physicBody;
            if (pb != null)
            {
                pb.AddForce(Vector3.up * 30f, ForceMode.Impulse);
            }
        }

        static void DisarmPlayer()
        {
            if (Player.currentCreature == null) return;
            Player.currentCreature.handLeft?.UnGrab(false);
            Player.currentCreature.handRight?.UnGrab(false);
        }

        static void ApplySlowMotion()
        {
            GameManager.local?.StartCoroutine(SlowMotionCoroutine());
        }

        static IEnumerator SlowMotionCoroutine()
        {
            var original = Time.timeScale;
            Time.timeScale = 0.3f;
            yield return new WaitForSecondsRealtime(5f);
            Time.timeScale = original;
        }

        // ── Location Checking ───────────────────────────────────────────────

        public static void CheckLocation(string locationName)
        {
            if (!Connected) return;
            long locationId = Session.Locations.GetLocationIdFromName("Blade and Sorcery", locationName);
            if (locationId < 0 || CheckedLocations.Contains(locationId)) return;

            CheckedLocations.Add(locationId);
            Session.Locations.CompleteLocationChecks(locationId);
            Debug.Log($"[Archipelago] Checked: {locationName}");
            SaveState();
        }

        // ── Game Event Hooks ────────────────────────────────────────────────

        static void OnCreatureKill(Creature creature, Player player, CollisionInstance collision, EventTime eventTime)
        {
            if (eventTime != EventTime.OnEnd) return;
            if (creature == Player.currentCreature) return;

            TotalKills++;

            // Check kill milestones
            int[] milestones = { 10, 25, 50, 100, 200, 500, 1000 };
            foreach (int m in milestones)
            {
                if (TotalKills >= m)
                    CheckLocation($"Defeat {m} Enemies");
            }
        }

        static void OnLevelLoad(LevelData levelData, LevelData.Mode mode, EventTime eventTime)
        {
            if (eventTime != EventTime.OnEnd) return;
            if (levelData == null) return;

            string levelId = levelData.id;

            // Block level entry if not unlocked (except Home, MainMenu, Shop, Tower)
            string[] alwaysAllowed = { "Home", "MainMenu", "Shop", "Tower", "Master", "EndSpace" };
            if (!alwaysAllowed.Contains(levelId) && !IsLevelUnlocked(levelId))
            {
                Debug.Log($"[Archipelago] Level {levelId} is locked! Returning to Home.");
                ShowNotification($"Level locked! Find the unlock item first.");
                GameManager.local?.StartCoroutine(ReturnToHome());
                return;
            }

            Debug.Log($"[Archipelago] Entered level: {levelId}");
        }

        static IEnumerator ReturnToHome()
        {
            yield return new WaitForSeconds(2f);
            // Load Home level via Level class
            var homeLevel = Catalog.GetData<LevelData>("Home");
            if (homeLevel != null && homeLevel.modes.Count > 0)
            {
                Level.current?.OnLevelLoadCoroutine(homeLevel, homeLevel.modes[0], null);
            }
        }

        public static bool IsLevelUnlocked(string levelId)
        {
            // Map game level IDs to our AP level names
            foreach (var kvp in _levelIdToName)
            {
                if (kvp.Key == levelId)
                    return UnlockedLevels.Contains(kvp.Value);
            }
            return true; // unknown levels are allowed
        }

        static readonly Dictionary<string, string> _levelIdToName = new()
        {
            {"Arena", "Arena"}, {"Canyon", "Canyon"}, {"Citadel", "Citadel"},
            {"Market", "Town Square"}, {"Sanctuary", "Sanctuary"},
            {"KharTibDesert", "Kharese Fortress"}, {"MadluMountains", "Madene Neutralizer"},
            {"RaktaDojo", "Raike Temple"}, {"SentaraShip", "Sentari Shipwreck"},
            {"DungeonOutpost", "Outpost"}, {"DungeonDalgarian", "Dalgarian Ruin"},
            {"DungeonForge", "Dalgarian Forge"}, {"DungeonSenate", "Dalgarian Senate"},
            {"DungeonTemple", "Dalgarian Temple"}, {"DungeonTownsquare", "Dalgarian Townsquare"},
            {"DungeonMuseum", "Dalgarian Museum"}, {"DungeonUndergroundLake", "Dalgarian Lake"},
            {"DungeonMonumentalWaterfall", "Dalgarian Waterfall"},
            {"DungeonRefinary", "Dalgarian Refinery"},
            {"DungeonChapel", "Outpost Chapel"}, {"DungeonLibrary", "Outpost Library"},
            {"DungeonWatermill", "Outpost Watermill"}, {"DungeonViaductZipline", "Outpost Viaduct"},
            {"DungeonCliffTerrace", "Outpost Terrace"}, {"DungeonCoastalFort", "Outpost Coastal Fort"},
            {"DungeonBelowTheBridge", "Outpost Underpass"},
            {"DungeonFallenCorridor", "Outpost Fallen Corridor"},
        };

        // ── Survival Wave Tracking ──────────────────────────────────────────

        public static void OnSurvivalWaveComplete(string mapName, int waveNumber)
        {
            if (!SurvivalWaves.ContainsKey(mapName))
                SurvivalWaves[mapName] = 0;
            SurvivalWaves[mapName] = Math.Max(SurvivalWaves[mapName], waveNumber);

            int[] checkpoints = { 5, 10, 15, 20 };
            foreach (int cp in checkpoints)
            {
                if (waveNumber >= cp)
                    CheckLocation($"{mapName} - Survive Wave {cp}");
            }
        }

        // ── Dungeon Completion ──────────────────────────────────────────────

        public static void OnDungeonComplete(string dungeonName)
        {
            CheckLocation($"{dungeonName} - Complete");
        }

        // ── Level Sandbox Clear ─────────────────────────────────────────────

        public static void OnLevelSandboxClear(string mapName)
        {
            CheckLocation($"{mapName} - Sandbox Clear");
        }

        // ── Crystal Hunt ────────────────────────────────────────────────────

        public static void OnCrystalHuntComplete(string locationName)
        {
            CheckLocation(locationName);
        }

        // ── Skill Learning ──────────────────────────────────────────────────

        public static void OnSkillLearned(string skillName)
        {
            CheckLocation($"Learn: {skillName}");
        }

        // ── Weapon Gating ───────────────────────────────────────────────────

        public static bool IsWeaponUnlocked(string itemId)
        {
            // If not connected, everything is available
            if (!Connected) return true;
            // Check if any weapon entry has this game_id
            return UnlockedWeapons.Any(w => true); // simplified; real check maps IDs
        }

        // ── Notifications ───────────────────────────────────────────────────

        static void ShowNotification(string message, bool isTrap = false)
        {
            Debug.Log($"[Archipelago] {message}");
            // Use the in-game display
            if (Player.currentCreature != null)
            {
                DisplayMessage.instance?.ShowMessage(
                    new DisplayMessage.MessageData(message, isTrap ? 10 : 1, 0f,
                        null, null, false, true, false, false,
                        MessageAnchorType.PlayerForwardWorldPosition,
                        null, true, 3f, null, false, null));
            }
        }

        // ── Death Link ──────────────────────────────────────────────────────

        public static void OnPlayerDeath()
        {
            if (!Connected) return;
            var slotData = Session.DataStorage.GetSlotData();
            if (slotData != null && slotData.ContainsKey("death_link") &&
                (long)slotData["death_link"] == 1)
            {
                Session.Socket.SendPacketAsync(new BouncePacket
                {
                    Tags = new List<string> { "DeathLink" },
                    Data = new Dictionary<string, Newtonsoft.Json.Linq.JToken>
                    {
                        ["time"] = DateTimeOffset.UtcNow.ToUnixTimeSeconds(),
                        ["source"] = Session.Players.GetPlayerName(Session.ConnectionInfo.Slot),
                        ["cause"] = "fell in battle",
                    }
                });
            }
        }

        // ── Persistence ─────────────────────────────────────────────────────

        static void SaveState()
        {
            try
            {
                var state = new ArchipelagoState
                {
                    UnlockedWeapons = UnlockedWeapons.ToList(),
                    UnlockedSpells = UnlockedSpells.ToList(),
                    UnlockedSkills = UnlockedSkills.ToList(),
                    UnlockedLevels = UnlockedLevels.ToList(),
                    UnlockedCrystals = UnlockedCrystals.ToList(),
                    CheckedLocations = CheckedLocations.ToList(),
                    TotalKills = TotalKills,
                    SurvivalWaves = SurvivalWaves,
                };
                var path = Path.Combine(Application.persistentDataPath, "archipelago_state.json");
                File.WriteAllText(path, JsonConvert.SerializeObject(state, Formatting.Indented));
            }
            catch (Exception ex)
            {
                Debug.LogError($"[Archipelago] Failed to save state: {ex.Message}");
            }
        }

        void LoadConfig()
        {
            if (File.Exists(_configPath))
            {
                _config = JsonConvert.DeserializeObject<ArchipelagoConfig>(
                    File.ReadAllText(_configPath));
            }
            else
            {
                _config = new ArchipelagoConfig();
                File.WriteAllText(_configPath, JsonConvert.SerializeObject(_config, Formatting.Indented));
            }

            // Load saved state
            var statePath = Path.Combine(Application.persistentDataPath, "archipelago_state.json");
            if (File.Exists(statePath))
            {
                var state = JsonConvert.DeserializeObject<ArchipelagoState>(
                    File.ReadAllText(statePath));
                if (state != null)
                {
                    UnlockedWeapons = new HashSet<string>(state.UnlockedWeapons ?? new());
                    UnlockedSpells = new HashSet<string>(state.UnlockedSpells ?? new());
                    UnlockedSkills = new HashSet<string>(state.UnlockedSkills ?? new());
                    UnlockedLevels = new HashSet<string>(state.UnlockedLevels ?? new());
                    UnlockedCrystals = new HashSet<string>(state.UnlockedCrystals ?? new());
                    CheckedLocations = new HashSet<long>(state.CheckedLocations ?? new());
                    TotalKills = state.TotalKills;
                    SurvivalWaves = state.SurvivalWaves ?? new();
                }
            }
        }
    }

    // ── Data Classes ────────────────────────────────────────────────────────

    [Serializable]
    public class ArchipelagoConfig
    {
        public string Server = "localhost";
        public int Port = 38281;
        public string SlotName = "Player1";
        public string Password = "";
    }

    [Serializable]
    public class ArchipelagoState
    {
        public List<string> UnlockedWeapons = new();
        public List<string> UnlockedSpells = new();
        public List<string> UnlockedSkills = new();
        public List<string> UnlockedLevels = new();
        public List<string> UnlockedCrystals = new();
        public List<long> CheckedLocations = new();
        public int TotalKills;
        public Dictionary<string, int> SurvivalWaves = new();
    }
}
