#!/usr/bin/env python3
"""Transforme le code de v2rayNG en Kaliss VPN. Lancer Ã  la racine du dÃ©pÃ´t.

Le script est idempotent dans ses effets visuels : il rÃ©Ã©crit intÃ©gralement
les ressources qu'il possÃ¨de (icÃ´nes, splash) et ne modifie les fichiers
partagÃ©s (thÃ¨me, gradle, manifeste) que par substitutions ciblÃ©es.
"""
import os
import re
from pathlib import Path

APP = Path("V2rayNG/app")
MAIN = APP / "src/main"
RES = MAIN / "res"
JAVA = MAIN / "java/com/v2ray/ang"

# ---------------------------------------------------------------- palette ----
# IdentitÃ© Kaliss : bleu nuit profond, cyan Ã©lectrique, or chaud.
NUIT = "0B1220"          # fond principal
NUIT_ABS = "070C16"      # creux de page
CARTE = "131C2E"         # cartes et feuilles
CARTE_HAUTE = "1A253A"   # Ã©lÃ©ments surÃ©levÃ©s
CARTE_MAX = "223049"     # bordures, sÃ©parateurs
CYAN = "22D3EE"          # accent principal
CYAN_PALE = "CFFAFE"     # texte sur accent
CYAN_FONCE = "0E4A57"    # conteneur d'accent
ENCRE_CYAN = "00252B"    # texte posÃ© sur le cyan
CYAN_PROFOND = "0891B2"  # variante lisible sur fond clair
OR = "FBBF24"            # accent secondaire
OR_FONCE = "3A2A00"      # texte sur l'or
TEXTE = "E6EDF7"         # texte principal sur fond sombre
TEXTE_DOUX = "9AA9C0"    # texte secondaire
TEXTE_LIGHT = "0B1220"
TEXTE_LIGHT_DOUX = "475569"
BORDURE = "334155"
BLANC = "F8FAFC"

SOMBRE = {
    "primary": CYAN, "onPrimary": ENCRE_CYAN,
    "primaryContainer": CYAN_FONCE, "onPrimaryContainer": CYAN_PALE,
    "secondary": OR, "onSecondary": OR_FONCE,
    "secondaryContainer": "4A3407", "onSecondaryContainer": "FDE9B8",
    "tertiary": "34D399", "onTertiary": "00382E",
    "tertiaryContainer": "064E3B", "onTertiaryContainer": "A7F3D0",
    "background": NUIT, "onBackground": TEXTE,
    "surface": NUIT, "onSurface": TEXTE, "surfaceTint": CYAN,
    "surfaceVariant": CARTE_HAUTE, "onSurfaceVariant": TEXTE_DOUX,
    "outline": BORDURE, "outlineVariant": "1E293B",
    "inverseSurface": TEXTE, "inverseOnSurface": NUIT,
    "inversePrimary": CYAN_PROFOND,
    "scrim": "000000",
    "surfaceContainerLowest": NUIT_ABS, "surfaceContainerLow": "0F1727",
    "surfaceContainer": CARTE, "surfaceContainerHigh": CARTE_HAUTE,
    "surfaceContainerHighest": CARTE_MAX,
}

CLAIR = {
    "primary": CYAN_PROFOND, "onPrimary": "FFFFFF",
    "primaryContainer": CYAN_PALE, "onPrimaryContainer": "083344",
    "secondary": "D97706", "onSecondary": "FFFFFF",
    "secondaryContainer": "FEF3C7", "onSecondaryContainer": "451A03",
    "tertiary": "059669", "onTertiary": "FFFFFF",
    "tertiaryContainer": "D1FAE5", "onTertiaryContainer": "022C22",
    "background": BLANC, "onBackground": TEXTE_LIGHT,
    "surface": "FFFFFF", "onSurface": TEXTE_LIGHT, "surfaceTint": CYAN_PROFOND,
    "surfaceVariant": "E2E8F0", "onSurfaceVariant": TEXTE_LIGHT_DOUX,
    "outline": "94A3B8", "outlineVariant": "CBD5E1",
    "inverseSurface": NUIT, "inverseOnSurface": BLANC,
    "inversePrimary": CYAN,
    "surfaceContainerLowest": "FFFFFF", "surfaceContainerLow": "F8FAFC",
    "surfaceContainer": "F1F5F9", "surfaceContainerHigh": "E8EEF6",
    "surfaceContainerHighest": "DDE5EF",
}

# Couleurs sÃ©mantiques (indicateurs d'Ã©tat, sÃ©parateurs).
SEMANTIQUES = {
    "colorPing": "34D399",
    "colorPingRed": "F87171",
    "colorConfigType": OR,
    "colorFabActive": CYAN,
    "colorFabInactiveLight": "94A3B8",
    "colorFabInactiveDark": "475569",
    "dividerColorLight": "E2E8F0",
    "dividerColorDark": CARTE_MAX,
}

MISSING: list[str] = []


# --------------------------------------------------------------- outils ----
def lire(fichier: Path) -> str:
    if not fichier.exists():
        raise SystemExit(f"ERREUR : fichier absent {fichier}")
    return fichier.read_text(encoding="utf-8")


def ecrire(fichier: Path, contenu: str) -> None:
    fichier.parent.mkdir(parents=True, exist_ok=True)
    fichier.write_text(contenu, encoding="utf-8")


def modifier(fichier: Path, motif: str, nouveau: str, count: int = 0) -> None:
    """Remplace un motif et Ã©choue explicitement s'il reste introuvable."""
    texte = lire(fichier)
    texte, n = re.subn(motif, nouveau, texte, count=count)
    if not n:
        raise SystemExit(f"ERREUR : '{motif}' introuvable dans {fichier}")
    ecrire(fichier, texte)


def appliquer(fichier: Path, motif: str, nouveau: str, deja: str) -> None:
    """Comme modifier(), mais accepte une seconde exÃ©cution sur un dÃ©pÃ´t dÃ©jÃ  brandÃ©."""
    if deja in lire(fichier):
        return
    modifier(fichier, motif, nouveau)


def teinter(bloc: str, palette: dict[str, str], section: str) -> str:
    """Applique une palette aux dÃ©clarations `nom = Color(0xFFxxxxxx)`."""
    for nom, couleur in palette.items():
        bloc, n = re.subn(
            rf"(\b{re.escape(nom)} = Color\(0xFF)[0-9A-Fa-f]{{6}}",
            rf"\g<1>{couleur}",
            bloc,
        )
        if not n:
            MISSING.append(f"{section}.{nom}")
    return bloc


# ------------------------------------------------- 1. identitÃ© de l'app ----
def renommer() -> None:
    for f in RES.glob("values*/strings.xml"):
        contenu = lire(f)
        if 'name="app_name"' in contenu:
            modifier(f, r'(name="app_name"[^>]*>)[^<]*', r"\1Kaliss VPN")

    # Nom du paquet : permet de cohabiter avec v2rayNG, et vÃ©rifie notre signature.
    gradle = APP / "build.gradle.kts"
    appliquer(gradle, r'applicationId = "com\.v2ray\.ang"',
              'applicationId = "com.kaliss.vpn"', 'applicationId = "com.kaliss.vpn"')
    # Nom des APK produits.
    appliquer(gradle, r'"v2rayNG_', '"KalissVPN_', '"KalissVPN_')
    # Marque lisible dans l'Ã©cran Â« Ã€ propos Â».
    if '-kaliss"' not in lire(gradle):
        modifier(gradle, r'versionName = "([^"]+)"', r'versionName = "\1-kaliss"')


# --------------------------------------------------------------- 2. thÃ¨me ----
def themer() -> None:
    theme = JAVA / "ui/mobile/compose/Theme.kt"
    texte = lire(theme)

    # SchÃ©ma clair
    i, j = texte.index("private val LightColor"), texte.index("private val DarkColor")
    texte = texte[:i] + teinter(texte[i:j], CLAIR, "LightColor") + texte[j:]

    # SchÃ©ma sombre
    i, j = texte.index("private val DarkColor"), texte.index("// Semantic Colors")
    texte = texte[:i] + teinter(texte[i:j], SOMBRE, "DarkColor") + texte[j:]
    ecrire(theme, texte)

    # Couleurs d'Ã©tat et sÃ©parateurs
    for nom, couleur in SEMANTIQUES.items():
        try:
            modifier(theme, rf"(\b{nom} = Color\(0xFF)\w{{6}}", rf"\g<1>{couleur}")
        except SystemExit:
            MISSING.append(f"Semantic.{nom}")

    # Le mode sombre devient l'expÃ©rience par dÃ©faut, et l'app garde son
    # identitÃ© mÃªme si Android propose une palette dynamique.
    appliquer(theme, r'(PREF_UI_MODE_NIGHT, )"0"\) \?: "0"', r'\1"2") ?: "2"',
              'PREF_UI_MODE_NIGHT, "2"')
    appliquer(theme, r"(PREF_DYNAMIC_COLOR, )true", r"\1false", "PREF_DYNAMIC_COLOR, false")


# ---------------------------------------------------------- 3. ressources ----
def chemin_degrade(path_data, debut, milieu, fin, x1, y1, x2, y2, retrait="    ") -> str:
    """Un <path> vectoriel rempli par un dÃ©gradÃ© linÃ©aire aapt Ã  trois arrÃªts."""
    p2, p3 = retrait + "    ", retrait + "        "
    return (
        f'{retrait}<path android:pathData="{path_data}">\n'
        f'{p2}<aapt:attr name="android:fillColor">\n'
        f'{p3}<gradient android:type="linear"\n'
        f'{p3}    android:startX="{x1}" android:startY="{y1}"\n'
        f'{p3}    android:endX="{x2}" android:endY="{y2}"\n'
        f'{p3}    android:startColor="#{debut}"\n'
        f'{p3}    android:centerColor="#{milieu}"\n'
        f'{p3}    android:endColor="#{fin}" />\n'
        f'{p2}</aapt:attr>\n'
        f'{retrait}</path>\n'
    )


BOUCLIER = "M54,24 L80,34 V54 C80,70 69,80 54,85 C39,80 28,70 28,54 V34 Z"
LETTRE_K = "M43,40 H50 V50 L60,40 H69 L56,53 L70,70 H61 L50,57 V70 H43 Z"
# DÃ©gradÃ© du bouclier : ciel clair en haut Ã  gauche vers cyan profond.
DEGRADE = ("7DD3FC", CYAN, "0E7490")


def vecteur(corps: str) -> str:
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<vector xmlns:android="http://schemas.android.com/apk/res/android"\n'
        '    xmlns:aapt="http://schemas.android.com/aapt"\n'
        '    android:width="108dp" android:height="108dp"\n'
        '    android:viewportWidth="108" android:viewportHeight="108">\n'
        f"{corps}</vector>\n"
    )


def icones() -> None:
    # Bouclier en dÃ©gradÃ© cyan, lettre K dÃ©coupÃ©e en bleu nuit.
    couches = (
        chemin_degrade(BOUCLIER, *DEGRADE, 26, 22, 82, 88)
        + f'    <path android:fillColor="#{NUIT}" android:pathData="{LETTRE_K}" />\n'
    )
    # MÃªme dessin, agrandi pour l'Ã©cran de dÃ©marrage (pas de zone de sÃ©curitÃ©).
    couches_splash = (
        '    <group android:scaleX="1.45" android:scaleY="1.45" '
        'android:pivotX="54" android:pivotY="54">\n'
        + chemin_degrade(BOUCLIER, *DEGRADE, 26, 22, 82, 88, retrait="        ")
        + f'        <path android:fillColor="#{NUIT}" android:pathData="{LETTRE_K}" />\n'
        + "    </group>\n"
    )
    # Monochrome (icÃ´nes thÃ©matiques Android 13+) : silhouette pleine, K Ã©vidÃ©.
    couches_mono = (
        '    <path android:fillColor="#FFFFFF" android:fillType="evenOdd"\n'
        f'        android:pathData="{BOUCLIER} {LETTRE_K}" />\n'
    )

    ecrire(RES / "drawable/ic_kaliss.xml", vecteur(couches))
    ecrire(RES / "drawable/ic_kaliss_splash.xml", vecteur(couches_splash))
    ecrire(RES / "drawable/ic_kaliss_mono.xml", vecteur(couches_mono))

    # IcÃ´ne adaptative : fond bleu nuit, avant-plan Kaliss.
    adaptative = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
        '    <background android:drawable="@color/ic_launcher_background" />\n'
        '    <foreground android:drawable="@drawable/ic_kaliss" />\n'
        '    <monochrome android:drawable="@drawable/ic_kaliss_mono" />\n'
        "</adaptive-icon>\n"
    )
    for nom in ("ic_launcher", "ic_launcher_round"):
        ecrire(RES / f"mipmap-anydpi-v26/{nom}.xml", adaptative)

    modifier(RES / "values/ic_launcher_background.xml", r"#\w{6,8}", f"#{NUIT}")


# ------------------------------------------------------ 4. Ã©cran d'accueil ----
def demarrage() -> None:
    # Pas de flash blanc au lancement : la fenÃªtre reprend les couleurs de marque.
    theme = RES / "values/themes.xml"
    modifier(theme, r'(<color name="window_background_light">)#[0-9A-Fa-f]+', rf"\g<1>#{BLANC}")
    modifier(theme, r'(<color name="window_background_dark">)#[0-9A-Fa-f]+', rf"\g<1>#{NUIT}")

    # Android 12+ : splash natif brandÃ© (bouclier sur fond bleu nuit).
    splash = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        "<resources>\n"
        '    <style name="AppThemeDayNight.NoActionBar" parent="AppThemeDayNight">\n'
        '        <item name="android:windowSplashScreenBackground">@color/ic_launcher_background</item>\n'
        '        <item name="android:windowSplashScreenAnimatedIcon">@drawable/ic_kaliss_splash</item>\n'
        '        <item name="android:windowSplashScreenAnimationDuration">200</item>\n'
        "    </style>\n"
        "</resources>\n"
    )
    cible = RES / "values-v31/themes.xml"
    if cible.exists():
        contenu = lire(cible)
        bloc = splash.split("<resources>\n", 1)[1].rsplit("</resources>", 1)[0]
        if "windowSplashScreenBackground" not in contenu:
            contenu = contenu.replace("</resources>", bloc + "</resources>")
            ecrire(cible, contenu)
    else:
        ecrire(cible, splash)


# ------------------------------------------------------ 5. manifeste / GPL ----
def manifeste() -> None:
    manifest = MAIN / "AndroidManifest.xml"
    contenu = lire(manifest)
    # Uniquement la balise <application> : les activitÃ©s portent aussi une icÃ´ne.
    if "android:roundIcon" not in contenu:
        contenu, n = re.subn(
            r'(android:icon="@mipmap/ic_launcher"\n(\s+)android:label="@string/app_name")',
            r'android:icon="@mipmap/ic_launcher"\n\2android:roundIcon="@mipmap/ic_launcher_round"\n\2android:label="@string/app_name"',
            contenu,
        )
        if n != 1:
            raise SystemExit("ERREUR : bloc <application> du manifeste inattendu")
        ecrire(manifest, contenu)


def source_gpl() -> None:
    """La GPL impose de pointer les mises Ã  jour vers le dÃ©pÃ´t de ce fork."""
    depot = os.environ.get("GITHUB_REPOSITORY")
    if not depot:
        print("! GITHUB_REPOSITORY absent : liens du dÃ©pÃ´t laissÃ©s vers l'amont.")
        return
    appliquer(JAVA / "AppConfig.kt", r"2dust/v2rayNG\b(?=[\"/])", depot, depot)


def main() -> None:
    if not APP.is_dir():
        raise SystemExit("ERREUR : lancez ce script Ã  la racine du dÃ©pÃ´t (V2rayNG/app introuvable).")

    renommer()
    themer()
    icones()
    demarrage()
    manifeste()
    source_gpl()

    if MISSING:
        print("! Ã‰lÃ©ments non trouvÃ©s (le dÃ©pÃ´t amont a peut-Ãªtre changÃ©) : "
              + ", ".join(MISSING))
    print("Kaliss VPN prÃªt Ã  compiler.")


if __name__ == "__main__":
    main()