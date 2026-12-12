using System.Collections.Generic;
using System.Linq;
using System.Reflection;
using HarmonyLib;
using ThunderRoad;
using UnityEngine;

namespace BASArchipelago.Patches
{
    /// <summary>
    /// Patches the item spawner UI and shop to filter out locked weapons.
    /// Players can only see/buy weapons they've received from the multiworld.
    /// </summary>
    [HarmonyPatch]
    public static class ItemSpawnerPatches
    {
        /// <summary>
        /// Patch UIItemSpawner to filter its item list.
        /// The spawner book uses a list of ItemData — we remove locked ones.
        /// </summary>
        [HarmonyPatch(typeof(UIItemSpawner), "RefreshItems")]
        [HarmonyPostfix]
        static void RefreshItems_Postfix(UIItemSpawner __instance)
        {
            if (!ArchipelagoMod.Connected) return;

            // Access the internal items list via reflection if needed
            var itemsField = AccessTools.Field(typeof(UIItemSpawner), "displayItems")
                          ?? AccessTools.Field(typeof(UIItemSpawner), "items");
            if (itemsField == null) return;

            var items = itemsField.GetValue(__instance);
            if (items is List<ItemData> itemList)
            {
                int before = itemList.Count;
                itemList.RemoveAll(item =>
                    item.type == ItemData.Type.Weapon &&
                    !ItemGateHandler.IsGameItemUnlocked(item.id));

                if (before != itemList.Count)
                    Debug.Log($"[Archipelago] Filtered spawner: {before} -> {itemList.Count} items");
            }
        }

        /// <summary>
        /// Patch the shop's BuyItems to prevent purchasing locked weapons.
        /// Shows a message instead of completing the transaction.
        /// </summary>
        [HarmonyPatch(typeof(Shop), "BuyItems")]
        [HarmonyPrefix]
        static bool BuyItems_Prefix(Shop __instance, List<ItemData> items)
        {
            if (!ArchipelagoMod.Connected) return true;

            var locked = items.Where(i =>
                i.type == ItemData.Type.Weapon &&
                !ItemGateHandler.IsGameItemUnlocked(i.id)).ToList();

            if (locked.Count > 0)
            {
                string names = string.Join(", ", locked.Select(i => i.displayName));
                Debug.Log($"[Archipelago] Blocked shop purchase of locked items: {names}");
                DisplayMessage.instance?.ShowMessage(
                    new DisplayMessage.MessageData(
                        $"Can't buy locked weapon! Find it in the multiworld first.",
                        5, 3f, null, null));
                return false;
            }
            return true;
        }

        /// <summary>
        /// Mark locked items visually in the spawner UI.
        /// Patches the item entry setup to add a lock indicator.
        /// </summary>
        [HarmonyPatch(typeof(UIItemSpawner), "SetupItemEntry")]
        [HarmonyPostfix]
        static void SetupItemEntry_Postfix(UIItemSpawner __instance, ItemData itemData, GameObject entry)
        {
            if (!ArchipelagoMod.Connected) return;
            if (itemData == null || entry == null) return;

            if (itemData.type == ItemData.Type.Weapon &&
                !ItemGateHandler.IsGameItemUnlocked(itemData.id))
            {
                // Dim the entry to show it's locked
                var canvasGroup = entry.GetComponent<CanvasGroup>();
                if (canvasGroup == null)
                    canvasGroup = entry.AddComponent<CanvasGroup>();
                canvasGroup.alpha = 0.3f;
                canvasGroup.interactable = false;
            }
        }
    }
}
