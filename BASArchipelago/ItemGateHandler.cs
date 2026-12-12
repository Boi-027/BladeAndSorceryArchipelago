using System.Collections.Generic;
using System.Linq;
using ThunderRoad;
using UnityEngine;

namespace BASArchipelago
{
    /// <summary>
    /// Gates weapon/spell access based on what the AP server has granted.
    /// Hooks into the item spawning system to prevent spawning locked items.
    /// </summary>
    public class ItemGateHandler : ThunderScript
    {
        // Maps AP item names to game item IDs
        static readonly Dictionary<string, string> _weaponNameToGameId = new()
        {
            {"Lumber Axe", "AxeLongOldLumber"}, {"Cleaver", "AxeShortCleaver"},
            {"Hatchet", "AxeShortHatchet"}, {"Battle Axe", "AxeLongBattle"},
            {"War Axe", "AxeLongWar"}, {"Dane Axe", "AxeLongDane"},
            {"Double Axe", "AxeLongDouble"}, {"Executioner Axe", "AxeLongExecution"},
            {"Seax", "SwordShortSeax"}, {"Warbrand", "SwordLongWarbrand"},
            {"Short Sword", "SwordShortAntique"}, {"Long Sword", "SwordLongAntique"},
            {"Broad Sword", "SwordLongBroad"}, {"Falchion", "SwordShortFalchion"},
            {"Rapier", "SwordShortRapier"}, {"Claymore", "SwordLongClaymore"},
            {"Skinning Knife", "DaggerSkinning"}, {"Antique Dagger", "DaggerAntique"},
            {"Common Dagger", "DaggerCommon"}, {"Stiletto", "DaggerStiletto"},
            {"Mallet", "MaceLongMallet"}, {"Blacksmith Hammer", "MaceShortBlacksmith"},
            {"Morning Star", "MaceShortMorningstar"}, {"War Hammer", "MaceLongWarhammer"},
            {"Flanged Mace", "MaceLongFlanged"}, {"Hayfork", "SpearHayfork"},
            {"Javelin", "SpearJavelin"}, {"Spear", "SpearCommon"},
            {"Halberd", "SpearHalberd"}, {"Shaman Staff", "StaffShaman"},
            {"Druid Staff", "StaffDruid"}, {"Scholar Staff", "StaffScholar"},
            {"Wooden Buckler", "BucklerWooden"}, {"Metal Buckler", "BucklerMetal"},
            {"Duelist Buckler", "BucklerDuelist"}, {"Tribal Shield", "ShieldTribal"},
            {"Tower Shield", "ShieldTower"}, {"Old Bow", "BowOld"},
            {"Common Bow", "BowCommon"},
            {"Khar-Tib Double Axe", "AxeKharTibDouble"},
            {"Khar-Tib Warpick", "AxeLongKharTibWarpick"},
            {"Khar-Tib Haladie", "DaggerKharTibHaladie"},
            {"Khar-Tib Khopesh", "SwordKharTibKhopesh"},
            {"Khar-Tib Shield", "ShieldKharTib"},
            {"Sentara Harpoon", "SpearSentaraHarpoon"},
            {"Sentara Boarding Axe", "AxeSentaraBoardingAxe"},
            {"Sentara Cutlass", "SwordSentaraCutlass"},
            {"Rakta Kama", "AxeShortRaktaKama"}, {"Rakta Kanabo", "MaceLongRaktaKanabo"},
            {"Rakta Sai", "DaggerRaktaSai"}, {"Rakta Katana", "SwordRaktaKatana"},
            {"Rakta Naginata", "SpearRaktaNaginata"},
            {"Madene Short Axe", "AxeShortMadlu"}, {"Madene Boomerang", "MadluBoomerang"},
            {"Madene Flail", "MadluFlail"}, {"Madene Icicle Sword", "MadluSwordIcicle"},
        };

        // Reverse lookup
        static readonly Dictionary<string, string> _gameIdToWeaponName;

        static ItemGateHandler()
        {
            _gameIdToWeaponName = _weaponNameToGameId.ToDictionary(kvp => kvp.Value, kvp => kvp.Key);
        }

        public override void ScriptLoaded(ModManager.ModData modData)
        {
            base.ScriptLoaded(modData);
            // We'll check on container/shop open if items should be visible
        }

        /// <summary>
        /// Returns true if the given game item ID is unlocked in the current AP session.
        /// </summary>
        public static bool IsGameItemUnlocked(string gameItemId)
        {
            if (!ArchipelagoMod.Connected) return true;

            if (_gameIdToWeaponName.TryGetValue(gameItemId, out string apName))
                return ArchipelagoMod.UnlockedWeapons.Contains(apName);

            return true; // non-weapon items are always available
        }

        /// <summary>
        /// Returns the set of unlocked game item IDs.
        /// </summary>
        public static HashSet<string> GetUnlockedGameItemIds()
        {
            if (!ArchipelagoMod.Connected)
                return new HashSet<string>(_weaponNameToGameId.Values);

            var unlocked = new HashSet<string>();
            foreach (var weaponName in ArchipelagoMod.UnlockedWeapons)
            {
                if (_weaponNameToGameId.TryGetValue(weaponName, out string gameId))
                    unlocked.Add(gameId);
            }
            return unlocked;
        }
    }
}
