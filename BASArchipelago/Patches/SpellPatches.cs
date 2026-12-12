using HarmonyLib;
using ThunderRoad;
using UnityEngine;

namespace BASArchipelago.Patches
{
    /// <summary>
    /// Prevents loading spells the player hasn't unlocked via Archipelago.
    /// Patches SpellCaster.LoadSpell to skip if the spell isn't received yet.
    /// </summary>
    [HarmonyPatch(typeof(SpellCaster))]
    public static class SpellPatches
    {
        /// <summary>
        /// Block spell loading if the spell isn't unlocked.
        /// SpellCaster.LoadSpell(SpellData) is called when the player selects a spell.
        /// </summary>
        [HarmonyPatch("LoadSpell")]
        [HarmonyPrefix]
        static bool LoadSpell_Prefix(SpellCaster __instance, SpellData spellData)
        {
            if (!ArchipelagoMod.Connected) return true;
            if (spellData == null) return true;

            string spellId = spellData.id;
            if (!IsSpellUnlocked(spellId))
            {
                Debug.Log($"[Archipelago] Blocked spell: {spellId} (not unlocked)");
                DisplayMessage.instance?.ShowMessage(
                    new DisplayMessage.MessageData(
                        $"Spell locked! Find {GetSpellDisplayName(spellId)} first.",
                        5, 2f, null, null));
                return false; // skip original method
            }
            return true;
        }

        /// <summary>
        /// Also patch AddSpell to prevent spells from being added to the caster
        /// through other code paths (crystal socketing, etc).
        /// </summary>
        [HarmonyPatch("AddSpell")]
        [HarmonyPrefix]
        static bool AddSpell_Prefix(SpellCaster __instance, SpellData spellData)
        {
            if (!ArchipelagoMod.Connected) return true;
            if (spellData == null) return true;

            return IsSpellUnlocked(spellData.id);
        }

        static bool IsSpellUnlocked(string spellId)
        {
            // Map game spell IDs to AP item names
            switch (spellId)
            {
                case "SpellFire":
                    return ArchipelagoMod.UnlockedSpells.Contains("Fire Spell") ||
                           ArchipelagoMod.UnlockedSpells.Contains("Progressive Fire");
                case "SpellFireMerge":
                    return ArchipelagoMod.UnlockedSpells.Contains("Fire Merge Spell") ||
                           HasProgressiveLevel("Progressive Fire", 2);
                case "SpellGravity":
                    return ArchipelagoMod.UnlockedSpells.Contains("Gravity Spell") ||
                           ArchipelagoMod.UnlockedSpells.Contains("Progressive Gravity");
                case "SpellGravityMerge":
                    return ArchipelagoMod.UnlockedSpells.Contains("Gravity Merge Spell") ||
                           HasProgressiveLevel("Progressive Gravity", 2);
                case "SpellLightning":
                    return ArchipelagoMod.UnlockedSpells.Contains("Lightning Spell") ||
                           ArchipelagoMod.UnlockedSpells.Contains("Progressive Lightning");
                case "SpellLightningMerge":
                    return ArchipelagoMod.UnlockedSpells.Contains("Lightning Merge Spell") ||
                           HasProgressiveLevel("Progressive Lightning", 2);
                default:
                    return true;
            }
        }

        static bool HasProgressiveLevel(string progressiveName, int level)
        {
            // Progressive items are received multiple times; count how many
            if (!ArchipelagoMod.Connected || ArchipelagoMod.Session == null) return false;
            int count = 0;
            foreach (var item in ArchipelagoMod.Session.Items.AllItemsReceived)
            {
                if (item.ItemName == progressiveName) count++;
            }
            return count >= level;
        }

        static string GetSpellDisplayName(string spellId) => spellId switch
        {
            "SpellFire" => "Fire Spell",
            "SpellFireMerge" => "Fire Merge Spell",
            "SpellGravity" => "Gravity Spell",
            "SpellGravityMerge" => "Gravity Merge Spell",
            "SpellLightning" => "Lightning Spell",
            "SpellLightningMerge" => "Lightning Merge Spell",
            _ => spellId,
        };
    }
}
