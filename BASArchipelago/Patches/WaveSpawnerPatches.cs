using HarmonyLib;
using ThunderRoad;
using UnityEngine;

namespace BASArchipelago.Patches
{
    /// <summary>
    /// Patches WaveSpawner to detect wave completions for AP location checks.
    /// </summary>
    [HarmonyPatch(typeof(WaveSpawner))]
    public static class WaveSpawnerPatches
    {
        [HarmonyPatch("OnWaveEnded")]
        [HarmonyPostfix]
        static void OnWaveEnded_Postfix()
        {
            Debug.Log("[Archipelago] WaveSpawner.OnWaveEnded fired");
            WaveEventHandler.OnWaveCompleted();
        }
    }
}
