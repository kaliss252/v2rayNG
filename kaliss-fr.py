#!/usr/bin/env python3
"""Interface franÃ§aise pour Kaliss VPN. Lancer Ã  la racine du dÃ©pÃ´t, aprÃ¨s kaliss.py.
CrÃ©e res/values-fr/strings.xml et autorise le franÃ§ais dans les locales du build."""
import re
from pathlib import Path

APP = Path("V2rayNG/app")
RES = APP / "src/main/res"
GRADLE = APP / "build.gradle.kts"
FR = RES / "values-fr/strings.xml"

TRADUCTION = r'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_widget_name">Interrupteur</string>
    <string name="app_tile_name">Interrupteur</string>
    <string name="app_tile_first_use">Ajoutez un profil dans l\'application avant d\'utiliser cette fonction.</string>
    <string name="navigation_drawer_open">Ouvrir le panneau de navigation</string>
    <string name="navigation_drawer_close">Fermer le panneau de navigation</string>
    <string name="migration_success">Migration des donnÃ©es rÃ©ussie !</string>
    <string name="action_stop_service">ArrÃªter le service</string>
    <string name="action_ok">OK</string>
    <string name="action_cancel">Annuler</string>
    <string name="migration_fail">Ã‰chec de la migration des donnÃ©es !</string>
    <string name="pull_down_to_refresh">Tirez vers le bas pour actualiser !</string>

    <string name="notification_channel_service">Service Kaliss VPN</string>
    <string name="notification_channel_subscription_updates">Mises Ã  jour des abonnements</string>
    <string name="notification_channel_connection_checks">VÃ©rifications de connexion</string>
    <string name="notification_action_stop_v2ray">ArrÃªter</string>
    <string name="toast_permission_denied">Permission refusÃ©e</string>
    <string name="toast_permission_denied_notification">Permission de notification refusÃ©e</string>
    <string name="notification_action_more">Appuyez pour en savoir plus</string>
    <string name="toast_services_start">DÃ©marrage du service</string>
    <string name="toast_services_stop">ArrÃªt du service</string>
    <string name="toast_services_success">Service dÃ©marrÃ© avec succÃ¨s</string>
    <string name="toast_services_failure">Ã‰chec du dÃ©marrage du service</string>

    <string name="title_server">Configurations</string>
    <string name="menu_item_add_config">Ajouter une configuration</string>
    <string name="menu_item_save_config">Enregistrer la configuration</string>
    <string name="menu_item_edit_config">Modifier la configuration</string>
    <string name="menu_item_del_config">Supprimer la configuration</string>
    <string name="menu_item_import_config_qrcode">Importer depuis un QR code</string>
    <string name="menu_item_import_config_clipboard">Importer depuis le presse-papiers</string>
    <string name="menu_item_import_config_local">Importer depuis un fichier local</string>
    <string name="menu_item_import_config_policy_group">Ajouter [Groupe de stratÃ©gies]</string>
    <string name="menu_item_import_config_proxy_chain">Ajouter [ChaÃ®ne de proxies]</string>
    <string name="menu_item_import_config_manually_vmess">Ajouter [VMess]</string>
    <string name="menu_item_import_config_manually_vless">Ajouter [VLESS]</string>
    <string name="menu_item_import_config_manually_ss">Ajouter [Shadowsocks]</string>
    <string name="menu_item_import_config_manually_socks">Ajouter [SOCKS]</string>
    <string name="menu_item_import_config_manually_http">Ajouter [HTTP]</string>
    <string name="menu_item_import_config_manually_trojan">Ajouter [Trojan]</string>
    <string name="menu_item_import_config_manually_wireguard">Ajouter [WireGuard]</string>
    <string name="menu_item_import_config_manually_hysteria2">Ajouter [Hysteria2]</string>
    <string name="confirm_delete_visible_profiles">Voulez-vous vraiment supprimer tous les profils actuellement affichÃ©s ?</string>
    <string name="confirm_delete_duplicate_profiles">Voulez-vous vraiment supprimer tous les profils en double affichÃ©s ?</string>
    <string name="confirm_delete_invalid_profiles">Testez d\'abord les profils. Voulez-vous vraiment supprimer tous les profils invalides affichÃ©s ?</string>
    <string name="confirm_delete_profile">Voulez-vous vraiment supprimer ce profil ?</string>
    <string name="confirm_delete_policy_group">Voulez-vous vraiment supprimer ce groupe de stratÃ©gies ?</string>
    <string name="confirm_delete_proxy_chain_member">Voulez-vous vraiment supprimer ce membre de la chaÃ®ne ?</string>
    <string name="confirm_delete_routing_rule">Voulez-vous vraiment supprimer cette rÃ¨gle de routage ?</string>
    <string name="confirm_delete_subscription_group">Voulez-vous vraiment supprimer ce groupe d\'abonnements ?</string>
    <string name="confirm_delete_asset_file">Voulez-vous vraiment supprimer ce fichier de ressources ?</string>
    <string name="confirm_delete_asset_source">Voulez-vous vraiment supprimer cette source de ressources ?</string>

    <string name="server_lab_remarks">remarques</string>
    <string name="server_lab_address">adresse</string>
    <string name="server_lab_port">port</string>
    <string name="server_lab_id">id</string>
    <string name="server_lab_alterid">alterId</string>
    <string name="server_lab_security">sÃ©curitÃ©</string>
    <string name="server_lab_network">RÃ©seau</string>
    <string name="server_lab_more_function">Transport</string>
    <string name="server_lab_head_type">type d\'en-tÃªte</string>
    <string name="server_lab_mode_type">mode gRPC</string>
    <string name="server_lab_request_host">hÃ´te</string>
    <string name="server_lab_request_host_http">hÃ´te http</string>
    <string name="server_lab_request_host_ws">hÃ´te ws</string>
    <string name="server_lab_request_host_httpupgrade">hÃ´te httpupgrade</string>
    <string name="server_lab_request_host_xhttp">hÃ´te xhttp</string>
    <string name="server_lab_request_host_h2">hÃ´te h2</string>
    <string name="server_lab_request_host_quic">SÃ©curitÃ© QUIC</string>
    <string name="server_lab_request_host_grpc">AutoritÃ© gRPC</string>
    <string name="server_lab_path">chemin</string>
    <string name="server_lab_path_ws">chemin ws</string>
    <string name="server_lab_path_httpupgrade">chemin httpupgrade</string>
    <string name="server_lab_path_xhttp">chemin xhttp</string>
    <string name="server_lab_path_h2">chemin h2</string>
    <string name="server_lab_path_quic">clÃ© QUIC</string>
    <string name="server_lab_path_kcp">graine kcp</string>
    <string name="server_lab_path_grpc">serviceName gRPC</string>
    <string name="server_lab_stream_fingerprint">Empreinte</string>
    <string name="server_lab_allow_insecure">allowInsecure</string>
    <string name="server_lab_address3">adresse</string>
    <string name="server_lab_port3">port</string>
    <string name="server_lab_id3">mot de passe</string>
    <string name="server_lab_security3">sÃ©curitÃ©</string>
    <string name="server_lab_id4">Mot de passe (facultatif)</string>
    <string name="server_lab_security4">Utilisateur (facultatif)</string>
    <string name="server_lab_encryption">chiffrement</string>
    <string name="server_lab_flow">flow</string>
    <string name="server_lab_public_key">PublicKey</string>
    <string name="server_lab_preshared_key">PreSharedKey (facultatif)</string>
    <string name="server_lab_short_id">ShortId</string>
    <string name="server_lab_secret_key">SecretKey</string>
    <string name="server_lab_reserved">RÃ©servÃ© (facultatif, sÃ©parÃ© par des virgules)</string>
    <string name="server_lab_local_address">Adresse locale (IPv4/IPv6 facultative, sÃ©parÃ©e par des virgules)</string>
    <string name="server_lab_local_mtu">MTU (facultatif, 1420 par dÃ©faut)</string>
    <string name="server_lab_remote_dns">remoteDNS (facultatif, IPv4/IPv6 sÃ©parÃ©s par des virgules)</string>
    <string name="server_lab_remote_dns_hint">Si vide, utilise %1$s par dÃ©faut. Les adresses IPv6 ne sont utilisÃ©es que si IPv6 est activÃ©.</string>
    <string name="server_lab_kcp_mtu">MTU mKCP (facultatif, 1350 par dÃ©faut)</string>
    <string name="server_lab_kcp_tti">TTI mKCP (facultatif, 50 ms par dÃ©faut)</string>
    <string name="toast_success">SuccÃ¨s</string>
    <string name="toast_failure">Ã‰chec</string>
    <string name="toast_none_data">Aucune donnÃ©e disponible</string>
    <string name="toast_incorrect_protocol">Protocole incorrect</string>
    <string name="toast_decoding_failed">Ã‰chec du dÃ©codage</string>
    <string name="title_file_chooser">SÃ©lectionner une configuration</string>
    <string name="toast_require_file_manager">Veuillez installer un gestionnaire de fichiers.</string>
    <string name="server_customize_config">Personnaliser la configuration</string>
    <string name="toast_config_file_invalid">Configuration invalide</string>
    <string name="server_lab_content">Contenu</string>
    <string name="toast_none_data_clipboard">Le presse-papiers est vide</string>
    <string name="toast_invalid_url">URL invalide</string>
    <string name="toast_insecure_url_protocol">N\'utilisez pas une URL d\'abonnement HTTP non sÃ©curisÃ©e</string>
    <string name="server_lab_need_inbound">VÃ©rifiez que le port d\'entrÃ©e correspond aux rÃ©glages</string>
    <string name="toast_malformed_json">Configuration invalide.</string>
    <string name="server_lab_request_host6">HÃ´te (SNI) (facultatif)</string>
    <string name="toast_action_not_allowed">Action non autorisÃ©e</string>
    <string name="server_obfs_password">Mot de passe Obfs</string>
    <string name="server_lab_port_hop">Saut de port (remplace le port)</string>
    <string name="server_lab_port_hop_interval">Intervalle de saut de port (secondes)</string>
    <string name="server_lab_bandwidth_down">Bande passante descendante (unitÃ©s : k/m/g/t)</string>
    <string name="server_lab_bandwidth_up">Bande passante montante (unitÃ©s : k/m/g/t)</string>
    <string name="server_lab_xhttp_mode">Mode XHTTP</string>
    <string name="server_lab_xhttp_extra">JSON brut XHTTP Extra, format : { XHTTPObject }</string>
    <string name="server_lab_final_mask">JSON brut finalMask, format : { FinalMaskObject }</string>
    <string name="server_lab_verify_peer_cert_by_name">VÃ©rifier le certificat du pair par nom</string>
    <string name="server_lab_pinned_ca256">Empreinte du certificat (SHA-256)</string>
    <string name="server_lab_browser_dialer">Activer le Browser Dialer</string>
    <string name="server_lab_browser_dialer_tip">Prend en charge uniquement xhttp (packet-up) et ws sortant ; les rÃ©glages TLS peuvent Ãªtre ignorÃ©s ou entrer en conflit</string>
    <string name="toast_allow_insecure_deprecated">Le nÅ“ud actuel utilise une connexion non chiffrÃ©e. Vos communications peuvent Ãªtre directement consultÃ©es par des infrastructures intermÃ©diaires contrÃ´lÃ©es par des gouvernements autoritaires.\nPour des raisons de sÃ©curitÃ©, ces nÅ“uds ne peuvent pas Ãªtre utilisÃ©s avec le cÅ“ur Xray 26.2.6+.\nS\'il s\'agit d\'un nÅ“ud auto-hÃ©bergÃ©, activez un chiffrement de sÃ©curitÃ© comme TLS, ou Ã©pinglez le certificat pinnedCA256.\nS\'il s\'agit d\'un nÅ“ud fourni par un opÃ©rateur, contactez-le pour finaliser la mise Ã  niveau technique.\n\nSi l\'opÃ©rateur refuse de coopÃ©rer, il est recommandÃ© de changer pour un opÃ©rateur plus attentif Ã  la sÃ©curitÃ© de ses utilisateurs.\nPour plus d\'informations, consultez https://github.com/2dust/v2rayN/discussions/9460</string>
    <string name="pinned_ca256_action_fetch">RÃ©cupÃ©rer l\'empreinte du certificat</string>
    <string name="toast_fetch_cert_sha256_success">Empreinte du certificat rÃ©cupÃ©rÃ©e</string>
    <string name="toast_fetch_cert_sha256_failed">Ã‰chec de la rÃ©cupÃ©ration de l\'empreinte du certificat</string>
    <string name="toast_asset_copy_failed">Ã‰chec de la copie, veuillez utiliser un gestionnaire de fichiers</string>
    <string name="menu_item_add_asset">Ajouter une ressource</string>
    <string name="menu_item_add_file">Ajouter des fichiers</string>
    <string name="menu_item_add_url">Ajouter une URL</string>
    <string name="menu_item_scan_qrcode">Scanner un QR code</string>
    <string name="menu_item_download_file">TÃ©lÃ©charger les fichiers</string>
    <string name="title_user_asset_add_url">Ajouter une URL de ressource</string>
    <string name="msg_file_not_found">Fichier introuvable</string>
    <string name="msg_remark_is_duplicate">Ce nom existe dÃ©jÃ </string>
    <string name="asset_geo_files_sources">Source des fichiers geo (facultatif)</string>
    <string name="msg_dialog_progress">Chargement</string>
    <string name="menu_item_search">Rechercher</string>
    <string name="menu_item_select_all">Tout sÃ©lectionner</string>
    <string name="menu_item_invert_selection">Inverser la sÃ©lection</string>
    <string name="msg_enter_keywords">Saisir des mots-clÃ©s</string>
    <string name="switch_bypass_apps_mode">Mode exclusion</string>
    <string name="menu_item_select_proxy_app">SÃ©lection automatique des applis Ã  proxifier</string>
    <string name="msg_downloading_content">TÃ©lÃ©chargement du contenu</string>
    <string name="menu_item_export_proxy_app">Exporter vers le presse-papiers</string>
    <string name="menu_item_import_proxy_app">Importer depuis le presse-papiers</string>
    <string name="per_app_proxy_settings">RÃ©glages par application</string>
    <string name="per_app_proxy_settings_enable">Activer par application</string>
    <string name="app_picker_unknown_app">Application inconnue (UID non reconnu)</string>

    <string name="title_settings">RÃ©glages</string>
    <string name="title_advanced">RÃ©glages avancÃ©s</string>
    <string name="title_core_settings">RÃ©glages du cÅ“ur</string>
    <string name="title_vpn_settings">RÃ©glages VPN</string>
    <string name="title_pref_per_app_proxy">Proxy par application</string>
    <string name="summary_pref_per_app_proxy">GÃ©nÃ©ral : les applis cochÃ©es passent par le proxy, les autres se connectent directement ;\nMode exclusion : les applis cochÃ©es se connectent directement, les autres passent par le proxy.\nL\'option de sÃ©lection automatique se trouve dans le menu.</string>
    <string name="title_pref_is_booted">Se connecter au dÃ©marrage</string>
    <string name="summary_pref_is_booted">Se connecte automatiquement au serveur sÃ©lectionnÃ© aprÃ¨s le dÃ©marrage de l\'appareil. Android peut restreindre les dÃ©marrages en arriÃ¨re-plan.</string>
    <string name="title_system_vpn_settings">RÃ©glages VPN Android</string>
    <string name="summary_system_vpn_settings">Ouvre les rÃ©glages VPN d\'Android pour configurer le VPN permanent, si l\'appareil le permet.</string>
    <string name="toast_system_vpn_settings_unavailable">Les rÃ©glages VPN du systÃ¨me ne sont pas disponibles.</string>
    <string name="subscription_updater_job_tips">La tÃ¢che s\'exÃ©cute en arriÃ¨re-plan et sa progression s\'affiche dans la notification.</string>
    <string name="title_pref_auto_test_after_update_subscription">Tester aprÃ¨s mise Ã  jour de l\'abonnement</string>
    <string name="summary_pref_auto_test_after_update_subscription">Les tests automatisÃ©s sont longs. Si activÃ©, la tÃ¢che s\'exÃ©cute en arriÃ¨re-plan ; sinon, elle s\'exÃ©cute sur la page actuelle.</string>
    <string name="title_pref_auto_remove_invalid_after_test">Supprimer les configurations invalides aprÃ¨s test</string>
    <string name="summary_pref_auto_remove_invalid_after_test">Les rÃ©sultats peuvent Ãªtre imprÃ©cis ; une configuration supprimÃ©e est irrÃ©cupÃ©rable.</string>
    <string name="title_pref_auto_sort_after_test">Trier aprÃ¨s les tests</string>
    <string name="summary_pref_auto_sort_after_test">Les rÃ©sultats peuvent Ãªtre imprÃ©cis ;</string>
    <string name="title_mux_settings">RÃ©glages Mux</string>
    <string-array name="mux_xudp_quic_entries">
        <item>rejeter</item>
        <item>autoriser</item>
        <item>ignorer</item>
    </string-array>
    <string name="title_pref_speed_enabled">Afficher le dÃ©bit</string>
    <string name="summary_pref_speed_enabled">Affiche les dÃ©bits actuels dans la notification.\nL\'icÃ´ne indique si le trafic proxy ou direct domine.</string>
    <string name="title_pref_sniffing_enabled">Activer le reniflage</string>
    <string name="summary_pref_sniffing_enabled">DÃ©tecte les domaines de destination Ã  partir du trafic (activÃ© par dÃ©faut).</string>
    <string name="title_pref_route_only_enabled">Activer routeOnly</string>
    <string name="summary_pref_route_only_enabled">Utiliser le domaine reniflÃ© uniquement pour le routage et conserver l\'adresse IP comme cible.</string>
    <string name="title_pref_local_dns_enabled">Activer le DNS local</string>
    <string name="summary_pref_local_dns_enabled">DNS traitÃ© par le module DNS du cÅ“ur (recommandÃ© pour contourner le LAN et les adresses de la Chine continentale)</string>
    <string name="title_pref_fake_dns_enabled">Activer FakeDNS</string>
    <string name="summary_pref_fake_dns_enabled">FakeDNS renvoie des adresses IP synthÃ©tiques pour les rÃ©solutions de domaine (plus rapide, mais peut ne pas fonctionner avec certaines applis).</string>
    <string name="title_pref_ipv6_enabled">Activer IPv6</string>
    <string name="summary_pref_ipv6_enabled">Ajouter une adresse IPv6 et des routes Ã  l\'interface VPN</string>
    <string name="title_pref_prefer_ipv6">PrÃ©fÃ©rer IPv6</string>
    <string name="summary_pref_prefer_ipv6">PrÃ©fÃ©rer les adresses IPv6 lors de la rÃ©solution des noms de domaine</string>
    <string name="title_pref_remote_dns">DNS distant (UDP/TCP/HTTPS/QUIC, facultatif)</string>
    <string name="title_pref_vpn_dns">DNS du VPN (IPv4/IPv6 uniquement)</string>
    <string name="title_pref_vpn_bypass_lan">Contourner le LAN en mode VPN</string>
    <string name="title_pref_vpn_interface_address">Adresse de l\'interface VPN</string>
    <string name="title_pref_vpn_mtu">MTU du VPN (1500 par dÃ©faut)</string>
    <string name="title_pref_domestic_dns">DNS direct (facultatif)</string>
    <string name="title_pref_dns_hosts">Correspondances DNS (format : domaine:adresse,â€¦)</string>
    <string name="summary_pref_dns_hosts">domaine:adresse,â€¦</string>
    <string name="title_pref_delay_test_url">URL de test de latence rÃ©elle</string>
    <string name="title_pref_real_ping_concurrency">Tests de latence simultanÃ©s</string>
    <string name="title_pref_ip_api_url">URL de test des informations de connexion</string>
    <string name="title_pref_proxy_sharing_enabled">Autoriser les connexions depuis le LAN</string>
    <string name="summary_pref_proxy_sharing_enabled">D\'autres appareils peuvent se connecter au proxy via votre adresse IP Ã  travers le proxy local. Ã€ activer uniquement sur un rÃ©seau de confiance pour Ã©viter les connexions non autorisÃ©es</string>
    <string name="toast_warning_pref_proxysharing_short">Autoriser les connexions depuis le LAN. VÃ©rifiez que vous Ãªtes sur un rÃ©seau de confiance</string>
    <string name="title_pref_socks_port">Port du proxy local</string>
    <string name="title_pref_enable_local_proxy">Activer le proxy local</string>
    <string name="summary_pref_enable_local_proxy">Si dÃ©sactivÃ©, aucun proxy SOCKS n\'est disponible : les mises Ã  jour d\'abonnement et actions similaires ne peuvent pas l\'utiliser</string>
    <string name="summary_pref_socks_enable_udp">L\'authentification SOCKS5 n\'est pas totalement sÃ»re avec UDP.</string>
    <string name="summary_pref_socks_port">Port du proxy local</string>
    <string name="title_pref_dynamic_socks_port">Activer le port de proxy local dynamique</string>
    <string name="summary_pref_dynamic_socks_port">Utiliser un port de proxy local alÃ©atoire pour chaque entrÃ©e</string>
    <string name="title_pref_socks_username">Nom d\'utilisateur du proxy local (facultatif)</string>
    <string name="summary_pref_socks_username">Nom d\'utilisateur</string>
    <string name="title_pref_socks_password">Mot de passe du proxy local (facultatif)</string>
    <string name="summary_pref_socks_password">Mot de passe</string>
    <string name="title_pref_local_dns_port">Port DNS local</string>
    <string name="summary_pref_local_dns_port">Port DNS local</string>
    <string name="title_pref_confirm_remove">Confirmation de suppression</string>
    <string name="summary_pref_confirm_remove">DÃ©termine si la suppression d\'une configuration demande une seconde confirmation</string>
    <string name="title_pref_append_http_proxy">Ajouter le proxy HTTP au VPN</string>
    <string name="summary_pref_append_http_proxy">Permettre aux navigateurs et applis compatibles d\'utiliser directement le proxy HTTP au lieu de l\'interface rÃ©seau virtuelle (Android 10+).</string>
    <string name="title_pref_double_column_display">Affichage en deux colonnes</string>
    <string name="summary_pref_double_column_display">Afficher la liste des profils sur deux colonnes pour montrer plus de contenu.</string>
    <string name="title_pref_group_all_display">Afficher un onglet Â« Tout Â»</string>
    <string name="summary_pref_group_all_display">Regrouper les profils de tous les abonnements dans un seul onglet.</string>

    <string name="title_pref_feedback">Retour d\'expÃ©rience</string>
    <string name="summary_pref_feedback">Proposer des amÃ©liorations ou signaler des bugs sur GitHub</string>
    <string name="summary_pref_tg_group">Rejoindre le groupe Telegram</string>
    <string name="toast_tg_app_not_found">Application Telegram introuvable</string>
    <string name="title_privacy_policy">Politique de confidentialitÃ©</string>
    <string name="title_qr_code">QR code</string>
    <string name="title_about">Ã€ propos</string>
    <string name="title_source_code">Code source</string>
    <string name="title_oss_license">Licences open source</string>
    <string name="title_translators">Traducteurs</string>
    <string name="title_tg_channel">Canal Telegram</string>
    <string name="title_pref_promotion">Promotion</string>
    <string name="title_pref_auto_update_subscription">Mettre Ã  jour automatiquement les abonnements</string>
    <string name="summary_pref_auto_update_subscription">Met Ã  jour vos abonnements automatiquement Ã  intervalles dÃ©finis, en arriÃ¨re-plan. Selon l\'appareil, cette fonction peut ne pas toujours fonctionner</string>
    <string name="title_pref_auto_update_interval">Intervalle de mise Ã  jour (minutes ; minimum 15)</string>
    <string name="title_core_loglevel">Niveau de journalisation</string>
    <string name="title_outbound_domain_resolve_method">RÃ©solution des domaines sortants</string>
    <string name="title_mode">Mode</string>
    <string name="title_mode_help">Appuyez pour plus d\'aide</string>
    <string name="title_language">Langue</string>
    <string name="title_ui_settings">RÃ©glages de l\'interface</string>
    <string name="title_pref_ui_mode_night">Mode d\'affichage</string>
    <string name="title_pref_dynamic_color">Activer la couleur dynamique</string>
    <string name="summary_pref_dynamic_color">Fonctionne uniquement sur Android 12+</string>
    <string name="title_pref_use_hev_tunnel">Utiliser Hev TUN</string>
    <string name="summary_pref_use_hev_tunnel">Si activÃ©, le TUN utilise hev-socks5-tunnel ; sinon, xray-core.</string>
    <string name="title_pref_hev_tunnel_loglevel">Niveau de journalisation Hev TUN</string>
    <string name="title_pref_hev_tunnel_rw_timeout">DÃ©lai lecture/Ã©criture Hev TUN (secondes ; dÃ©fauts TCP/UDP : 300/60)</string>
    <string name="title_mode_settings">RÃ©glages du mode</string>
    <string name="title_root_mode_enabled">Activer le mode root (utilisateurs root)</string>
    <string name="summary_root_mode_enabled">Utiliser l\'accÃ¨s root pour un proxying transparent de bas niveau. Le mode root gÃ¨re directement le trafic rÃ©seau au lieu du service VPN Android. Le mode standard, le routage par application et les rÃ©glages VPN ne s\'appliquent pas en mode root.</string>
    <string name="toast_root_required">L\'accÃ¨s root est nÃ©cessaire pour cette fonction</string>
    <string name="title_root_lan_sharing">Partager le VPN avec le LAN / les appareils connectÃ©s (root)</string>
    <string name="summary_root_lan_sharing">Acheminer le trafic des appareils en partage de connexion Wi-Fi et USB via le VPN.</string>
    <string name="logcat_copy">Copier</string>
    <string name="logcat_clear">Effacer</string>
    <string name="logcat_share">Partager le journal</string>
    <string name="title_service_restart">RedÃ©marrer le service</string>
    <string name="title_del_all_config">Supprimer les configurations</string>
    <string name="title_del_duplicate_config">Supprimer les configurations en double</string>
    <string name="title_del_invalid_config">Supprimer les configurations invalides</string>
    <string name="title_export_all">Exporter les configurations vers le presse-papiers</string>
    <string name="title_sub_setting">Abonnements</string>
    <string name="sub_setting_remarks">Remarques</string>
    <string name="sub_setting_url">URL facultative</string>
    <string name="sub_setting_request_headers">En-tÃªtes de requÃªte (format JSON)</string>
    <string name="sub_setting_filter">Filtre de remarques (expression rÃ©guliÃ¨re)</string>
    <string name="sub_setting_enable">Activer la mise Ã  jour</string>
    <string name="sub_auto_update">Activer la mise Ã  jour automatique</string>
    <string name="sub_allow_insecure_url">Autoriser les adresses HTTP non sÃ©curisÃ©es</string>
    <string name="sub_setting_pre_profile">Proxy d\'entrÃ©e</string>
    <string name="sub_setting_next_profile">Proxy de sortie</string>
    <string name="sub_setting_pre_profile_tip">VÃ©rifiez que les remarques des configurations existent et sont uniques</string>
    <string name="sub_setting_entry_proxy_tip">Le proxy sÃ©lectionnÃ© est ajoutÃ© avant chaque profil de cet abonnement comme premier maillon de la chaÃ®ne.</string>
    <string name="sub_setting_exit_proxy_tip">Le proxy sÃ©lectionnÃ© est ajoutÃ© aprÃ¨s chaque profil de cet abonnement comme dernier maillon de la chaÃ®ne.</string>
    <string name="toast_invalid_update_interval">Intervalle invalide. Le minimum est de 15 minutes.</string>
    <string name="title_sub_update">Mettre Ã  jour l\'abonnement</string>
    <string name="title_ping_all_server">Tester les latences TCP (TCPing)</string>
    <string name="title_real_ping_all_server">Tester les latences rÃ©elles</string>
    <string name="title_user_asset_setting">Fichiers de ressources</string>
    <string name="title_sort_by_test_results">Trier par rÃ©sultats de test</string>
    <string name="title_filter_config">Filtrer les configurations</string>
    <string name="filter_config_all">Tout</string>
    <string name="summary_scan_qrcode">Appuyez sur l\'Ã©cran pour ouvrir la camÃ©ra et scanner</string>
    <string name="title_del_duplicate_config_count">Supprimer %d configurations en double</string>
    <string name="title_del_config_count">Supprimer %d configurations</string>
    <string name="title_import_config_count">Importer %d configurations</string>
    <string name="title_export_config_count">Exporter %d configurations</string>
    <plurals name="title_update_config_count">
        <item quantity="one">Mise Ã  jour de %1$d configuration</item>
        <item quantity="other">Mise Ã  jour de %1$d configurations</item>
    </plurals>
    <plurals name="title_update_asset_count">
        <item quantity="one">%1$d fichier de ressources mis Ã  jour</item>
        <item quantity="other">%1$d fichiers de ressources mis Ã  jour</item>
    </plurals>
    <string name="title_update_subscription_result">%1$d configurations mises Ã  jour (%2$d rÃ©ussies, %3$d Ã©chouÃ©es, %4$d ignorÃ©es)</string>
    <string name="title_update_subscription_no_subscription">Aucun abonnement</string>
    <string name="toast_server_not_found_in_group">Serveur sÃ©lectionnÃ© introuvable dans le groupe actuel</string>
    <string name="title_locate_selected_config">Localiser la configuration sÃ©lectionnÃ©e</string>
    <string name="tasker_start_service">DÃ©marrer le service</string>
    <string name="tasker_setting_confirm">Confirmer</string>

    <string name="routing_settings_domain_strategy">StratÃ©gie de domaine</string>
    <string name="routing_settings_title">RÃ©glages de routage</string>
    <string name="routing_settings_tips">Une rÃ¨gle ne s\'applique que si toutes les conditions configurÃ©es sont remplies (ET). Les rÃ¨gles sont vÃ©rifiÃ©es de haut en bas ; la premiÃ¨re correspondance s\'applique.</string>
    <string name="routing_settings_comma_tip">SÃ©parez plusieurs entrÃ©es par des virgules (,).</string>
    <string name="routing_settings_save">Enregistrer</string>
    <string name="routing_settings_delete">Effacer</string>
    <string name="routing_settings_rule_title">RÃ©glages de la rÃ¨gle de routage</string>
    <string name="routing_settings_add_rule">Ajouter une rÃ¨gle</string>
    <string name="routing_settings_import_predefined_rulesets">Importer des ensembles de rÃ¨gles prÃ©dÃ©finis</string>
    <string name="routing_settings_import_rulesets_tip">Les ensembles existants seront supprimÃ©s. Continuer ?</string>
    <string name="routing_settings_import_rulesets_from_clipboard">Importer un ensemble de rÃ¨gles depuis le presse-papiers</string>
    <string name="routing_settings_import_rulesets_from_qrcode">Importer un ensemble de rÃ¨gles depuis un QR code</string>
    <string name="routing_settings_export_rulesets_to_clipboard">Exporter l\'ensemble de rÃ¨gles vers le presse-papiers</string>
    <string name="routing_settings_locked">VerrouillÃ© ; conserver cette rÃ¨gle lors de l\'import de prÃ©rÃ©glages</string>
    <string name="routing_settings_process">process (nom de paquet â€” pris en charge uniquement avec Xray TUN, routeOnly activÃ© et Android 10+)</string>
    <string name="routing_settings_process_select">SÃ©lectionner un nom de paquet</string>
    <string name="routing_settings_outbound_tag_hint">proxy / direct / block / &lt;%1$s&gt;</string>
    <string name="connection_test_pending">VÃ©rifier la connectivitÃ©</string>
    <string name="connection_test_testing">Test en coursâ€¦</string>
    <string name="connection_test_testing_count">Test de %d configurationsâ€¦</string>
    <string name="connection_test_available">Connexion rÃ©ussie en %1$s</string>
    <string name="server_test_delay_value">%1$d ms</string>
    <string name="connection_test_error">Ã‰chec du test de connexion : %s</string>
    <string name="connection_test_fail">Internet indisponible</string>
    <string name="connection_test_error_status_code">Code d\'erreur : #%d</string>
    <string name="connection_connected">ConnectÃ©. Appuyez pour vÃ©rifier la connexion.</string>
    <string name="connection_not_connected">Non connectÃ©</string>
    <string name="connection_running_task_left">Tests en cours : %s</string>
    <string name="import_subscription_success">Abonnement importÃ©</string>
    <string name="import_subscription_failure">Ã‰chec de l\'import de l\'abonnement</string>
    <string name="title_fragment_settings">RÃ©glages de fragmentation</string>
    <string name="title_pref_fragment_packets">Paquets de fragmentation</string>
    <string name="title_pref_fragment_length">Longueur de fragmentation (min-max)</string>
    <string name="title_pref_fragment_interval">Intervalle de fragmentation (min-max)</string>
    <string name="title_pref_fragment_enabled">Activer la fragmentation</string>
    <string name="title_pref_fragment_maxsplit">Division maximale</string>
    <string name="title_observatory_settings">RÃ©glages Observatory</string>
    <string name="title_pref_observatory_least_ping_interval">Intervalle leastPing</string>
    <string name="title_pref_observatory_least_load_interval">Intervalle leastLoad</string>
    <string name="title_pref_observatory_least_load_method">MÃ©thode HTTP leastLoad</string>
    <string name="title_pref_observatory_least_load_sampling">Ã‰chantillonnage leastLoad</string>
    <string name="title_pref_observatory_least_load_timeout">DÃ©lai leastLoad</string>
    <string name="toast_invalid_observatory_duration">DurÃ©e invalide. Utilisez une valeur comme 3m ou 30s.</string>
    <string name="toast_invalid_observatory_sampling">Ã‰chantillonnage invalide. Utilisez un nombre positif.</string>
    <string name="update_check_for_update">Rechercher une mise Ã  jour</string>
    <string name="update_already_latest_version">Vous avez dÃ©jÃ  la derniÃ¨re version</string>
    <string name="update_new_version_found">Nouvelle version trouvÃ©e : %s</string>
    <string name="update_now">Mettre Ã  jour</string>
    <string name="update_check_pre_release">VÃ©rifier les prÃ©versions</string>
    <string name="update_checking_for_update">Recherche de mise Ã  jourâ€¦</string>
    <string name="title_policy_group_type">Type de groupe de stratÃ©gies</string>
    <string name="title_policy_group_subscription_id">Depuis le groupe d\'abonnements</string>
    <string name="title_policy_group_subscription_filter">Filtre regex sur les remarques</string>
    <string name="title_policy_group_test_outbounds">Tester les sorties</string>
    <string name="title_policy_group_fallback">Sortie de secours (facultative)</string>
    <string name="server_proxy_chain_members">Membres de la chaÃ®ne de proxies</string>
    <string name="server_proxy_chain_pick_members">Appuyez ici pour choisir un membre</string>
    <string name="server_proxy_chain_member_unselected">SÃ©lectionner un membre</string>
    <string name="server_proxy_chain_members_unselected">Veuillez sÃ©lectionner un membre pour chaque ligne de la chaÃ®ne</string>
    <string name="server_proxy_chain_members_insufficient">Membres insuffisants</string>
    <string name="server_proxy_chain_members_invalid">Membres de chaÃ®ne invalides : %1$s</string>
    <string name="title_configuration_backup_restore">Sauvegarde et restauration</string>
    <string name="title_configuration_backup">Sauvegarder la configuration</string>
    <string name="title_configuration_restore">Restaurer la configuration</string>
    <string name="title_profile_storage_cleanup">RÃ©parer le stockage des profils</string>
    <string name="summary_profile_storage_cleanup">Supprimer les donnÃ©es de profil inutilisÃ©es</string>
    <string name="message_profile_storage_cleanup">Supprimer les donnÃ©es de profil qui ne sont plus utilisÃ©es par aucun groupe ? Les profils sÃ©lectionnÃ©s et les donnÃ©es non classifiables seront conservÃ©s.</string>
    <string name="toast_profile_storage_cleanup">Profils inutilisÃ©s supprimÃ©s : %1$d</string>
    <string name="toast_profile_storage_cleanup_skipped">Le stockage des profils n\'a pas pu Ãªtre classÃ© de maniÃ¨re sÃ»re. Rien n\'a Ã©tÃ© supprimÃ©.</string>
    <string name="title_configuration_share">Partager la configuration</string>
    <string name="title_webdav_config_setting">RÃ©glages WebDAV</string>
    <string name="title_webdav_config_setting_unknown">Veuillez d\'abord configurer WebDAV.</string>
    <string name="title_webdav_url">URL du serveur WebDAV</string>
    <string name="title_webdav_user">Nom d\'utilisateur</string>
    <string name="title_webdav_pass">Mot de passe</string>
    <string name="title_webdav_remote_path">RÃ©pertoire distant (facultatif)</string>
    <string name="share_method_qrcode">QR code</string>
    <string name="share_method_clipboard">Copier le lien du profil</string>
    <string name="share_method_full_content">Copier la configuration complÃ¨te</string>
    <string name="action_edit">Modifier</string>
    <string name="action_delete">Supprimer</string>
    <string name="action_close">Fermer</string>
    <string name="share_subscription_qrcode">QR code</string>
    <string name="share_subscription_clipboard">Exporter vers le presse-papiers</string>

    <string-array name="mode_entries">
        <item>VPN</item>
        <item>Proxy uniquement</item>
    </string-array>
    <string-array name="browser_dialer_mode">
        <item>DÃ©sactiver</item>
        <item>OkHttp</item>
        <item>WebView</item>
    </string-array>
    <string-array name="ui_mode_night">
        <item>Suivre le systÃ¨me</item>
        <item>Clair</item>
        <item>Sombre</item>
    </string-array>
    <string name="routing_preset_china_whitelist">Liste blanche Chine</string>
    <string name="routing_preset_china_blacklist">Liste noire Chine</string>
    <string name="routing_preset_global">Global</string>
    <string name="routing_preset_iran_whitelist">Liste blanche Iran</string>
    <string name="routing_preset_russia_whitelist">Liste blanche Russie</string>
    <string-array name="vpn_bypass_lan">
        <item>Suivre la configuration</item>
        <item>Contourner</item>
        <item>Ne pas contourner</item>
    </string-array>
    <string-array name="outbound_domain_resolve_method">
        <item>Ne pas rÃ©soudre</item>
        <item>RÃ©soudre et ajouter aux hÃ´tes DNS</item>
        <item>RÃ©soudre et remplacer le domaine</item>
    </string-array>
    <string-array name="policy_group_type">
        <item>Latence minimale</item>
        <item>Charge minimale</item>
        <item>AlÃ©atoire</item>
        <item>Alternance</item>
    </string-array>
    <string name="backup_location_local">Local</string>

    <string name="acc_refresh">Actualiser le journal</string>
    <string name="toast_permission_denied_for">Permission %1$s refusÃ©e</string>
    <string name="acc_add_subscription">Ajouter un abonnement</string>
    <string name="toast_malformed_json_detail">Configuration invalide : %1$s</string>
    <string name="acc_add_asset">Ajouter une source de ressources</string>
    <string name="acc_download_file">TÃ©lÃ©charger les fichiers de ressources</string>
    <string name="acc_qr_code">QR code</string>
    <string name="acc_copy_log">Copier le journal</string>
    <string name="acc_clear_log">Effacer le journal</string>
    <string name="acc_add_rule">Ajouter une rÃ¨gle de routage</string>
    <string name="acc_start">DÃ©marrer le service</string>
    <string name="acc_stop">ArrÃªter le service</string>
    <string name="acc_back">Retour</string>
    <string name="acc_search">Rechercher</string>
    <string name="acc_add">Ajouter une configuration</string>
    <string name="acc_more">Plus d\'options</string>
    <string name="acc_selected_server">SÃ©lectionnÃ©</string>
    <string name="acc_share_subscription">Partager le lien d\'abonnement</string>
    <string name="acc_share_log">Partager le journal</string>
    <string name="acc_remove">Retirer le membre de la chaÃ®ne</string>
    <string name="acc_add_member">Ajouter un membre Ã  la chaÃ®ne</string>
    <string name="acc_start_scanner">DÃ©marrer le scanner QR</string>
    <string name="acc_stop_scanner">ArrÃªter le scanner QR</string>
    <string name="acc_turn_torch_on">Allumer la lampe</string>
    <string name="acc_turn_torch_off">Ã‰teindre la lampe</string>
    <string name="acc_select_image">Choisir une image Ã  scanner</string>
    <string name="acc_locked">Cette rÃ¨gle est conservÃ©e lors de l\'import de prÃ©rÃ©glages</string>
    <string name="acc_open_menu">Ouvrir le menu</string>
    <string name="acc_edit">Modifier</string>
    <string name="acc_delete">Supprimer</string>
    <string name="acc_save">Enregistrer</string>
    <string name="acc_update_subscriptions">Mettre Ã  jour les abonnements</string>
    <string name="acc_per_app_proxy_information">Informations sur le proxy par application</string>
    <string name="permission_camera">CamÃ©ra</string>
    <string name="permission_notification">Notifications</string>
    <string name="permission_local_network">RÃ©seau local</string>
    <string name="subscription_update_updating">Mise Ã  jour de l\'abonnement : %1$s</string>
    <string name="subscription_update_progress">Test de %2$s : %1$s</string>
    <string name="tasker_blurb_start">DÃ©marrer %1$s</string>
    <string name="tasker_blurb_stop">ArrÃªter %1$s</string>
    <string name="connection_test_empty_message">aucun dÃ©tail disponible</string>
    <string name="value_unknown">inconnu</string>
    <string name="sub_info_open_support">Ouvrir le lien d\'assistance</string>
    <string name="sub_info_open_page">Ouvrir la page de l\'abonnement</string>
    <string name="sub_info_unlimited">IllimitÃ©</string>
    <!-- Mux (nouvelles clÃ©s server_lab_*) -->
    <string name="server_lab_mux_enabled">Activer Mux</string>
    <string name="server_lab_summary_mux_enabled">RÃ©duit la latence de la poignÃ©e de main, mais peut diminuer le dÃ©bit en streaming, en tÃ©lÃ©chargement ou lors des tests de vitesse</string>
    <string name="server_lab_mux_max_inner_conns">Connexions internes TCP max</string>
    <string name="server_lab_mux_max_reuse_times">RÃ©utilisations TCP max</string>
    <string name="server_lab_mux_xudp_max_inner_conns">Connexions internes XUDP max</string>
    <string name="server_lab_mux_xudp_max_reuse_times">RÃ©utilisations XUDP max</string>
    <string name="server_lab_mux_xudp_proxy_udp443">Traitement de UDP/443 dans le tunnel mux</string>
    <!-- MASQUE -->
    <string name="menu_item_import_config_manually_masque">Ajouter [MASQUE]</string>
    <string name="server_lab_request_host_masque">HÃ´te MASQUE</string>
    <string name="server_lab_path_masque">chemin MASQUE</string>
    <string name="server_lab_masque_warp_settings">WARP</string>
    <string name="server_lab_masque_warp_private_key">PrivateKey WARP</string>
    <string name="server_lab_masque_warp_public_key">PublicKey WARP</string>
    <string name="server_lab_min_packet_size">Taille minimale des paquets (facultatif, 512 par dÃ©faut)</string>
    <string name="server_lab_max_packet_size">Taille maximale des paquets (facultatif, 1200 par dÃ©faut)</string>
    <string name="server_lab_local_address_hint">Si vide, utilise %1$s par dÃ©faut. Les adresses IPv6 ne sont utilisÃ©es que si IPv6 est activÃ©.</string>
    <!-- XDRIVE et Obfs -->
    <string name="server_lab_xdrive_service">service xdrive</string>
    <string name="server_lab_xdrive_remote_folder">dossier distant xdrive</string>
    <string name="server_lab_xdrive_secrets">secrets xdrive, sÃ©parÃ©s par des virgules (Google Drive : ClientID,ClientSecret,RefreshToken ; S3 : AccessKey,SecretKey[,SessionToken])</string>
    <string name="server_lab_xdrive_extra">JSON brut xdrive Extra, format : { XDriveObject } (s3, template, xmuxâ€¦)</string>
    <string name="server_obfs_type">Type Obfs</string>
    <!-- DNS -->
    <string name="title_pref_dns_validate_region">Valider la rÃ©gion</string>
    <string name="summary_pref_dns_validate_region">VÃ©rifie la rÃ©gion des rÃ©sultats DNS locaux et revient au DNS distant en cas d\'incohÃ©rence.</string>
    <string name="title_dns_parallel_query">RequÃªtes DNS parallÃ¨les</string>
    <string name="summary_dns_parallel_query">Interroge plusieurs serveurs DNS en parallÃ¨le et retient la rÃ©ponse la plus rapide.</string>
    <string name="title_dns_serve_stale">DNS Serve Stale</string>
    <string name="summary_dns_serve_stale">RÃ©duit les attentes de rÃ©solution DNS : les rÃ©sultats expirÃ©s restent utilisÃ©s pendant la rÃ©cupÃ©ration du plus rÃ©cent.</string>
    <!-- Actions et libellÃ©s divers -->
    <string name="action_start_scan">DÃ©marrer le scan</string>
    <string name="action_stop_scan">ArrÃªter le scan</string>
    <string name="action_torch">Lampe</string>
    <string name="action_select_image">Choisir une image</string>
    <string name="action_info">Infos</string>
    <string name="action_add_subscription">Ajouter un abonnement</string>
    <string name="action_share">Partager</string>
    <string name="action_update_subscriptions">Mettre Ã  jour les abonnements</string>
    <string name="action_exit">Quitter</string>
    <string name="action_back">Retour</string>
    <string name="action_more">Plus</string>
    <string name="action_clear">Effacer</string>
    <string name="title_sub_update_more">Mettre Ã  jour l\'abonnement (Plus)</string>
    <string name="routing_settings_enable_rule">Activer la rÃ¨gle</string>
    <string name="title_pref_hysteria_port_hopping_interval">Intervalle de saut de port (secondes ou min-max)</string>
    <string name="acc_invalid_field_value">Valeur invalide</string>
    <string name="connection_connected_tv">ConnectÃ©</string>
    <string name="logcat_update">Mettre Ã  jour</string>
</resources>
'''


def main():
    if not GRADLE.is_file():
        raise SystemExit("ERREUR : build.gradle.kts introuvable. Lancer Ã  la racine du dÃ©pÃ´t.")

    FR.parent.mkdir(parents=True, exist_ok=True)
    FR.write_text(TRADUCTION, encoding="utf-8")

    texte = GRADLE.read_text(encoding="utf-8")
    if '"fr"' not in texte:
        nouveau, n = re.subn(
            r'(localeFilters \+= listOf\(\s*\n(\s*)"en",)',
            lambda m: f'{m.group(1)}\n{m.group(2)}"fr",',
            texte,
            count=1,
        )
        if not n:
            raise SystemExit(
                "ERREUR : liste localeFilters introuvable dans build.gradle.kts. "
                "Ajoutez \"fr\" Ã  la main."
            )
        GRADLE.write_text(nouveau, encoding="utf-8")
        print("FranÃ§ais ajoutÃ© aux locales du build.")
    else:
        print("FranÃ§ais dÃ©jÃ  prÃ©sent dans les locales du build.")

    print(f"Traduction franÃ§aise Ã©crite : {FR}")


if __name__ == "__main__":
    main()