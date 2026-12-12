using System.Collections.Generic;
using HarmonyLib;
using ThunderRoad;
using UnityEngine;

namespace BASArchipelago.Patches
{
    /// <summary>
    /// Patches item containers (loot chests, weapon racks, etc.) to only
    /// spawn weapons the player has unlocked. Locked weapons get replaced
    /// with AP-themed placeholder items.
    /// </summary>
    [HarmonyPatch]
    public static class ContainerPatches
    {
        /// <summary>
        /// Patch Container.SpawnItem to gate weapon spawns from containers.
        /// If a container tries to spawn a locked weapon, replace it with a
        /// crystal shard (visual indicator that there's something here).
        /// </summary>
        [HarmonyPatch(typeof(ContainerData), "PickItemData")]
        [HarmonyPostfix]
        static void PickItemData_Postfix(ref ItemData __result)
        {
            if (!ArchipelagoMod.Connected) return;
            if (__result == null) return;

            if (__result.type == ItemData.Type.Weapon &&
                !ItemGateHandler.IsGameItemUnlocked(__result.id))
            {
                Debug.Log($"[Archipelago] Container tried to spawn locked weapon: {__result.id}, replacing with crystal shard");
                // Replace with a blank crystal as a visual "this is a randomized slot"
                var replacement = Catalog.GetData<ItemData>("Crystal_Small_01_Shard");
                if (replacement != null)
                    __result = replacement;
            }
        }

        /// <summary>
        /// Patch loot table picks to respect AP unlocks.
        /// LootTable.Pick() is used by dungeons and survival to drop items.
        /// </summary>
        [HarmonyPatch(typeof(LootTable), "Pick")]
        [HarmonyPostfix]
        static void LootTablePick_Postfix(ref ItemData __result)
        {
            if (!ArchipelagoMod.Connected) return;
            if (__result == null) return;

            if (__result.type == ItemData.Type.Weapon &&
                !ItemGateHandler.IsGameItemUnlocked(__result.id))
            {
                Debug.Log($"[Archipelago] Loot table tried to drop locked weapon: {__result.id}");
                var replacement = Catalog.GetData<ItemData>("Crystal_Small_01_Shard");
                if (replacement != null)
                    __result = replacement;
            }
        }
    }

    /// <summary>
    /// Patches skill tree to track when players learn skills (AP location checks)
    /// and to gate skills that haven't been received yet.
    /// </summary>
    [HarmonyPatch]
    public static class SkillPatches
    {
        // Map of game skill IDs to AP-friendly names for location checks
        static readonly Dictionary<string, string> _skillIdToName = new()
        {
            {"ChainLightning", "Chain Lightning"}, {"LightningStrike", "Lightning Strike"},
            {"Electromagnetism", "Electromagnetism"}, {"Arcwire", "Arcwire"},
            {"FireBreath", "Fire Breath"}, {"Conflagration", "Conflagration"},
            {"BurningGrasp", "Burning Grasp"}, {"FanTheFlames", "Fan The Flames"},
            {"ForceChoke", "Force Choke"}, {"ForcePunch", "Force Punch"},
            {"GravityHammer", "Gravity Hammer"}, {"FloatingGrasp", "Floating Grasp"},
            {"DiveStrike", "Dive Strike"}, {"Flykick", "Fly Kick"},
            {"BruteForce", "Brute Force"}, {"BoostJump", "Boost Jump"},
            {"CombatFocus", "Combat Focus"}, {"DilationBubble", "Dilation Bubble"},
            {"FocusedReflexes", "Focused Reflexes"}, {"Discombobulate", "Discombobulate"},
            {"EmergencyExit", "Emergency Exit"},
        };

        /// <summary>
        /// When a skill is learned in-game, send the AP location check.
        /// Patches the skill unlock method.
        /// </summary>
        [HarmonyPatch(typeof(SkillData), "Load")]
        [HarmonyPostfix]
        static void SkillLoad_Postfix(SkillData __instance)
        {
            if (!ArchipelagoMod.Connected) return;
            if (__instance == null) return;

            if (_skillIdToName.TryGetValue(__instance.id, out string apName))
            {
                ArchipelagoMod.OnSkillLearned(apName);
            }
        }

        /// <summary>
        /// Gate skill usage — if the AP hasn't sent the skill item,
        /// prevent it from activating.
        /// </summary>
        [HarmonyPatch(typeof(SkillData), "OnSkillLoaded")]
        [HarmonyPrefix]
        static bool OnSkillLoaded_Prefix(SkillData __instance)
        {
            if (!ArchipelagoMod.Connected) return true;
            if (__instance == null) return true;

            if (_skillIdToName.TryGetValue(__instance.id, out string apName))
            {
                string apItemName = $"Skill: {apName}";
                if (!ArchipelagoMod.UnlockedSkills.Contains(apName))
                {
                    Debug.Log($"[Archipelago] Blocked skill: {__instance.id} (not received)");
                    return false;
                }
            }
            return true;
        }
    }
}
