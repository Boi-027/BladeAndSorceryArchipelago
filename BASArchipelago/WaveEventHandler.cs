using System.Collections.Generic;
using ThunderRoad;
using UnityEngine;

namespace BASArchipelago
{
    /// <summary>
    /// Hooks into wave/survival events to trigger AP location checks.
    /// Uses Harmony to patch WaveSpawner since its events aren't static.
    /// </summary>
    public class WaveEventHandler : ThunderScript
    {
        public static int CurrentWave { get; set; }
        public static string CurrentMapName { get; set; }
        public static bool InSurvival { get; set; }

        static readonly Dictionary<string, string> _mapIdToName = new()
        {
            {"Arena", "Arena"}, {"Canyon", "Canyon"}, {"Citadel", "Citadel"},
            {"Market", "Town Square"}, {"Sanctuary", "Sanctuary"},
            {"KharTibDesert", "Kharese Fortress"}, {"MadluMountains", "Madene Neutralizer"},
            {"RaktaDojo", "Raike Temple"}, {"SentaraShip", "Sentari Shipwreck"},
        };

        public override void ScriptLoaded(ModManager.ModData modData)
        {
            base.ScriptLoaded(modData);
            EventManager.onLevelLoad += OnLevelLoad;
            EventManager.OnDungeonSuccessEvent += OnDungeonSuccess;
        }

        public override void ScriptDisable()
        {
            EventManager.onLevelLoad -= OnLevelLoad;
            EventManager.OnDungeonSuccessEvent -= OnDungeonSuccess;
            base.ScriptDisable();
        }

        void OnLevelLoad(LevelData levelData, LevelData.Mode mode, EventTime eventTime)
        {
            if (eventTime != EventTime.OnEnd || levelData == null) return;

            CurrentWave = 0;
            InSurvival = false;

            if (_mapIdToName.TryGetValue(levelData.id, out string mapName))
            {
                CurrentMapName = mapName;
                InSurvival = true;
                Debug.Log($"[Archipelago] Tracking waves for: {mapName}");
            }
        }

        /// <summary>
        /// Called by WaveSpawnerPatches when a wave completes.
        /// </summary>
        public static void OnWaveCompleted()
        {
            CurrentWave++;
            if (!InSurvival || string.IsNullOrEmpty(CurrentMapName)) return;
            Debug.Log($"[Archipelago] Wave {CurrentWave} cleared on {CurrentMapName}");
            ArchipelagoMod.OnSurvivalWaveComplete(CurrentMapName, CurrentWave);
        }

        static void OnDungeonSuccess(LevelInstance levelInstance)
        {
            if (levelInstance?.LevelData == null) return;
            string levelId = levelInstance.LevelData.id;
            // Map dungeon IDs to AP location names
            var dungeonNames = new Dictionary<string, string>
            {
                {"DungeonOutpost", "Outpost"}, {"DungeonChapel", "Outpost Chapel"},
                {"DungeonLibrary", "Outpost Library"}, {"DungeonWatermill", "Outpost Watermill"},
                {"DungeonViaductZipline", "Outpost Viaduct"}, {"DungeonCliffTerrace", "Outpost Terrace"},
                {"DungeonCoastalFort", "Outpost Coastal Fort"}, {"DungeonBelowTheBridge", "Outpost Underpass"},
                {"DungeonFallenCorridor", "Outpost Fallen Corridor"},
                {"DungeonDalgarian", "Dalgarian Ruin"}, {"DungeonForge", "Dalgarian Forge"},
                {"DungeonSenate", "Dalgarian Senate"}, {"DungeonTemple", "Dalgarian Temple"},
                {"DungeonTownsquare", "Dalgarian Townsquare"}, {"DungeonMuseum", "Dalgarian Museum"},
                {"DungeonUndergroundLake", "Dalgarian Lake"},
                {"DungeonMonumentalWaterfall", "Dalgarian Waterfall"},
                {"DungeonRefinary", "Dalgarian Refinery"},
            };
            if (dungeonNames.TryGetValue(levelId, out string name))
            {
                Debug.Log($"[Archipelago] Dungeon success: {name}");
                ArchipelagoMod.OnDungeonComplete(name);
            }
        }
    }
}
