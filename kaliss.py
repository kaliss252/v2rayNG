#!/usr/bin/env python3
"""Interface Kaliss : tableau de bord sur l'accueil. Lancer Ã  la racine du dÃ©pÃ´t,
aprÃ¨s kaliss.py. Ne modifie que l'accueil ; les rÃ©glages suivent la palette du thÃ¨me."""
import re
from pathlib import Path

APP = Path("V2rayNG/app")
COMPONENT = APP / "src/main/java/com/v2ray/ang/ui/mobile/main/component"
SCREEN = COMPONENT / "MainScreen.kt"
DASHBOARD = COMPONENT / "KalissDashboard.kt"

TABLEAU = '''package com.v2ray.ang.ui.mobile.main.component

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

private val KalissCard = Color(0xFF131C2E)
private val KalissInk = Color(0xFFE6EEF8)
private val KalissMuted = Color(0xFF8FA3BF)
private val KalissLine = Color(0xFF22304A)
private val KalissOnAccent = Color(0xFF00252B)

/** Bandeau d'accueil Kaliss : Ã©tat de la connexion, action principale, raccourcis. */
@Composable
fun KalissDashboard(
    isRunning: Boolean,
    statusText: String,
    onToggle: () -> Unit,
    onNavigate: (MainDestination) -> Unit,
    modifier: Modifier = Modifier
) {
    val accent = if (isRunning) MaterialTheme.colorScheme.primary
    else MaterialTheme.colorScheme.secondary

    Column(
        modifier = modifier
            .fillMaxWidth()
            .padding(horizontal = 16.dp, vertical = 8.dp),
        verticalArrangement = Arrangement.spacedBy(8.dp)
    ) {
        Row(
            modifier = Modifier.fillMaxWidth(),
            verticalAlignment = Alignment.CenterVertically
        ) {
            Box(
                modifier = Modifier
                    .size(24.dp)
                    .clip(CircleShape)
                    .background(KalissCard)
                    .border(1.dp, accent, CircleShape),
                contentAlignment = Alignment.Center
            ) {
                Text(
                    text = "K",
                    color = accent,
                    fontSize = 12.sp,
                    fontWeight = FontWeight.Bold
                )
            }
            Text(
                text = "  KALISS",
                color = KalissInk,
                fontSize = 13.sp,
                fontWeight = FontWeight.SemiBold,
                letterSpacing = 2.sp
            )
            Box(modifier = Modifier.weight(1f))
            Text(
                text = if (isRunning) "EN LIGNE" else "HORS LIGNE",
                color = accent,
                fontSize = 10.sp,
                letterSpacing = 1.sp
            )
        }

        Row(
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(16.dp))
                .background(KalissCard)
                .padding(14.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            Box(
                modifier = Modifier
                    .size(8.dp)
                    .clip(CircleShape)
                    .background(accent)
            )
            Column(
                modifier = Modifier
                    .weight(1f)
                    .padding(start = 10.dp)
            ) {
                Text(
                    text = statusText,
                    color = KalissInk,
                    fontSize = 15.sp,
                    fontWeight = FontWeight.Medium
                )
                Text(
                    text = "Kaliss VPN",
                    color = KalissMuted,
                    fontSize = 11.sp
                )
            }
            Box(
                modifier = Modifier
                    .clip(RoundedCornerShape(10.dp))
                    .background(accent)
                    .clickable { onToggle() }
                    .padding(horizontal = 18.dp, vertical = 10.dp)
            ) {
                Text(
                    text = if (isRunning) "ArrÃªter" else "Connecter",
                    color = if (isRunning) KalissCard else KalissOnAccent,
                    fontSize = 12.sp,
                    fontWeight = FontWeight.SemiBold
                )
            }
        }

        Row(
            modifier = Modifier.fillMaxWidth(),
            horizontalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            KalissTile(
                label = "Abonnements",
                modifier = Modifier.weight(1f)
            ) { onNavigate(MainDestination.Subscriptions) }
            KalissTile(
                label = "Routage",
                modifier = Modifier.weight(1f)
            ) { onNavigate(MainDestination.Routing) }
            KalissTile(
                label = "RÃ©glages",
                modifier = Modifier.weight(1f)
            ) { onNavigate(MainDestination.Settings) }
        }
    }
}

@Composable
private fun KalissTile(
    label: String,
    modifier: Modifier = Modifier,
    onClick: () -> Unit
) {
    Box(
        modifier = modifier
            .clip(RoundedCornerShape(12.dp))
            .background(KalissCard)
            .border(1.dp, KalissLine, RoundedCornerShape(12.dp))
            .clickable { onClick() }
            .padding(vertical = 12.dp),
        contentAlignment = Alignment.Center
    ) {
        Text(
            text = label,
            color = KalissInk,
            fontSize = 11.sp,
            textAlign = TextAlign.Center
        )
    }
}
'''


def modifier(fichier, motif, nouveau, count=0):
    texte = fichier.read_text(encoding="utf-8")
    texte, n = re.subn(motif, nouveau, texte, count=count)
    if not n:
        raise SystemExit(f"ERREUR : '{motif}' introuvable dans {fichier}")
    fichier.write_text(texte, encoding="utf-8")


def main():
    if not SCREEN.is_file():
        raise SystemExit(
            "ERREUR : MainScreen.kt introuvable. Lancer Ã  la racine du dÃ©pÃ´t "
            "et aprÃ¨s kaliss.py."
        )

    avant = SCREEN.read_text(encoding="utf-8")
    if "KalissDashboard(" in avant:
        print("Interface Kaliss dÃ©jÃ  appliquÃ©e, rien Ã  faire.")
        return

    ancre = "                    ) {\n                        if (groups.size > 1) {"
    if ancre not in avant:
        raise SystemExit(
            "ERREUR : point d'insertion introuvable dans MainScreen.kt "
            "(la structure amont a changÃ©)."
        )

    DASHBOARD.write_text(TABLEAU, encoding="utf-8")

    insertion = (
        "                    ) {\n"
        "                        KalissDashboard(\n"
        "                            isRunning = isRunning,\n"
        "                            statusText = displayText,\n"
        "                            onToggle = { onAction(MainAction.ToggleService) },\n"
        "                            onNavigate = onNavigate\n"
        "                        )\n\n"
        "                        if (groups.size > 1) {"
    )
    SCREEN.write_text(avant.replace(ancre, insertion, 1), encoding="utf-8")

    print("Interface Kaliss : tableau de bord installÃ© sur l'accueil.")


if __name__ == "__main__":
    main()