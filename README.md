# Epicode Cybersecurity Analyst – esercizi e progetti

Archivio del lavoro svolto durante il corso full-time **Epicode Cybersecurity Analyst** (3 mesi, gennaio–aprile 2025).
Contiene report in PDF, screenshot di laboratorio, file Cisco Packet Tracer e alcuni script Python.
Le tre Build Week sono progetti di gruppo del team **WolfGuard**; il resto sono esercizi giornalieri individuali.

Tutte le attività offensive sono state eseguite in laboratorio: VM vulnerabili (Metasploitable 2, DVWA, VulnHub), sandbox ANY.RUN e reti virtuali VirtualBox.

---

## Highlights

| Argomento | Materiale | Cosa contiene |
|---|---|---|
| Malware analysis e reverse engineering | [Build Week 3 – presentazione](Unit3/WOLFGUARD%20BW3/Malware%20analysis%20and%20reverse%20engineering.pdf) | Lavoro di gruppo. Analisi statica e dinamica di un rogue (AdwCleaner.exe) con PEStudio, CFF Explorer, Procmon, Regshot e ANY.RUN, analisi di link sospetti, estrazione di un eseguibile da un PCAP, esfiltrazione via DNS con Kibana, Security Onion, sorgente di MyDoom, buffer overflow con Immunity Debugger e mona.py |
| Report di incidente con IOC | [Report completo AdwCleaner.exe](Unit3/WOLFGUARD%20BW3/Esercizio%201/Report%20Completo%20Esercizio%201.pdf) | Report scritto: hash, file droppato, persistenza tramite chiave `Run` del registro, dominio contattato, raccomandazioni |
| Web e system exploitation | [Build Week 2 – presentazione](Unit2/BUILDWEEK2/Build%20Week%20Unit%202%20WolfGuard%20Team_compressed%20.pdf) | Lavoro di gruppo. SQL injection e XSS stored su DVWA (low/medium, Burp Repeater), buffer overflow in C, exploit di Metasploitable e Windows 10 con Metasploit, tre macchine black box (Jangow01, Empire: Lupin One, box del corso) fino all'accesso root |
| Pentest end-to-end | [Catena BSides Vancouver 2018](Unit2/extra) | 23 screenshot in sequenza: host discovery con nmap, gobuster, robots.txt, wpscan, Hydra su SSH, upload di una web shell tramite plugin WordPress, enumerazione utenti, accesso SSH e privilege escalation a root |
| Controllo accessi (Windows Server) | [Report gruppi e permessi](Unit3/Week10/W10L5/Report%20Creazione%20gruppi%20windows%20server.pdf) · [presentazione](Unit3/Week10/W10L5/Presentazione%20creazione%20gruppi%20windows%20server.pdf) | Windows Server 2022 e Active Directory: OU e gruppi di sicurezza "Amministrazione" e "Utenti Standard", Full Control contro sola lettura sulle cartelle condivise, RDP solo agli amministratori, AppLocker, verifica dei permessi con utenti di prova |
| Attacchi all'autenticazione | [Hydra su SSH e FTP](Unit2/Week6/S6L5/esercitazione%2007.03.pdf) · [cracking hash MD5](Unit2/Week6/S6L4/esercizio%2006.03.pdf) · [credenziali HTTP vs HTTPS](Unit3/Week11/W11L5/EsercitazioneW11L5.pdf) | Brute force su servizi con password deboli, hash recuperati con SQLi e craccati con John the Ripper, credenziali in chiaro in una POST HTTP intercettata con Wireshark |
| SIEM e monitoraggio | [Splunk](Unit3/Week10/W10L1) · [Wazuh](Unit3/Week10/W10L2/Extra_Wazuh.pdf) | Screenshot di forwarder e ricerca in Splunk; installazione di Wazuh (OVA) con agent su Kali |
| Threat intelligence | [IOC da cattura di rete](Unit3/Week9/W9L5/Esercitazione%20Threat%20Intelligence%20%26%20IOC.pdf) | Individuazione di IOC in un PCAP, ipotesi sul vettore di attacco, azioni di mitigazione |
| Progettazione di rete | [Relazione progetto Theta](Unit1/Week4%20BW/1.%20Theta%20-%20Relazione%20progetto%20di%20rete.pdf) | Lavoro di gruppo. Rete aziendale con DMZ, firewall perimetrale, IDS/IPS e NAS su Packet Tracer, test, script di verifica e preventivo |
| Script Python | [Build Week 1 – script](Unit1/Week4%20BW) | Verifica dei metodi HTTP abilitati, tester di richieste HTTP, port scanner TCP, interprete Brainfuck usato per decodificare un messaggio nascosto |

---

## Indice per unità

### Unit 1 – Networking e fondamenti

| Settimana | Esercizio | Argomento |
|---|---|---|
| Week 1 | [Esercizio 1](Unit1/Week1/Esercizio%201%2027.01/Screen%20Win10%20Metasploitable.png) | Setup del laboratorio VirtualBox (Windows 10, Metasploitable) |
| Week 1 | [Esercizio 2](Unit1/Week1/esercizio%202%2028.01/esercizio.txt) | Subnetting: network, gateway e broadcast da indirizzo e prefisso |
| Week 1 | [Esercizio 3](Unit1/Week1/esercizio%203%2029.01/Immagine.png) | Rete su Packet Tracer e test di connettività |
| Week 1 | [Esercizio 4](Unit1/Week1/esercizio%204%2030.01/Relazione%20Esercizio.pdf) | Comunicazione a livello 2 e 3 tra reti diverse su Packet Tracer |
| Week 1 | [Esercitazione](Unit1/Week1/esercitazione%2031.01/Esercitazione.pdf) ([.pkt](Unit1/Week1/esercitazione%2031.01/esercitazione.pkt)) | Rete segmentata con 4 VLAN |
| Week 2 | [DHCP](Unit1/Week2/03.02/Documento%205.pdf) ([.pkt](Unit1/Week2/03.02/Esercizio%2003.02.pkt)) | Configurazione di un server DHCP |
| Week 2 | [Esercizio C](Unit1/Week2/04.02/esercizio.png) | Programma C di esempio |
| Week 2 | [Esercitazione](Unit1/Week2/Esercitazione%2007.02/Esercitazione_week2.pdf) | Code review di un programma Python: casi non gestiti ed errori |
| Week 3 | [Scheduling](Unit1/Week3/10.02/Esercizio%2010.02.png) | Scheduling dei processi (mono-tasking, multi-tasking, time-sharing) |
| Week 3 | [Comando find](Unit1/Week3/11.02/Esercizio%2011.02.png) | Ricerca di file da terminale Linux |
| Week 3 | [DVWA](Unit1/Week3/12.02/esercizio%2012.02.png) | Primo approccio a DVWA |
| Week 3 | [Cifratura e firma](Unit1/Week3/13.02/esercizio%2013.02.png) | Cifratura e firma digitale con chiavi RSA in Python |
| Week 3 | [pfSense](Unit1/Week3/Esercitazione%2014.02/Esercitazione%2014.02.pdf) | Policy firewall su pfSense |
| Build Week 1 | [Cartella](Unit1/Week4%20BW) · [rete WolfGuard (.pkt)](Unit1/Wolf%20Guard/RETE%20THETA%20WOLF%201.0.0Luca.pkt) | Progetto di rete Theta: relazione, Packet Tracer, script, preventivo |

### Unit 2 – Offensive security

| Settimana | Esercizio | Argomento |
|---|---|---|
| Week 5 | [S5L2](Unit2/Week5/S5L2/esercizio%2025.02.pdf) | Scansioni nmap su Metasploitable (OS fingerprint, SYN scan, version detection) |
| Week 5 | [S5L4](Unit2/Week5/S5L4/esercitazione%2027.02.pdf) | Social engineering: tecniche e difese |
| Week 5 | [S5L5](Unit2/Week5/S5L5/esercitazione%2028.02.pdf) | Scenario di phishing simulato (email scritta con l'aiuto di un'AI) e segnali per riconoscerla |
| Week 6 | [S6L1](Unit2/Week6/S6L1/upload%20shell.png) | Upload di una web shell su DVWA intercettato con Burp Suite |
| Week 6 | [S6L2](Unit2/Week6/S6L2/esercizio%2004.03.pdf) | XSS reflected e SQL injection su DVWA |
| Week 6 | [S6L3](Unit2/Week6/S6L3/Esercizio%2005.03.pdf) | Simulazione di UDP flood in laboratorio con script Python |
| Week 6 | [S6L4](Unit2/Week6/S6L4/esercizio%2006.03.pdf) | Cracking di hash MD5 con John the Ripper |
| Week 6 | [S6L5](Unit2/Week6/S6L5/esercitazione%2007.03.pdf) | Authentication cracking con Hydra (SSH, FTP) |
| Week 7 | [S7L1](Unit2/Week7/S7L1/esercizio%2010.03.pdf) | Exploit di vsftpd con Metasploit |
| Week 7 | [S7L2](Unit2/Week7/S7L2/esercizio%2011.03.pdf) | Telnet su Metasploitable con Metasploit |
| Week 7 | [S7L4](Unit2/Week7/S7L4/esercizio%2013.03.pdf) | Sessione Meterpreter su Windows 10 tramite Icecast |
| Week 7 | [S7L5](Unit2/Week7/S7L5/esercitazione%2014.03.pdf) | Exploit Java RMI e raccolta di informazioni di rete |
| Build Week 2 | [Presentazione](Unit2/BUILDWEEK2/Build%20Week%20Unit%202%20WolfGuard%20Team_compressed%20.pdf) | Vedi Highlights |
| Extra | [Screenshot](Unit2/extra) | Catena di attacco BSides Vancouver 2018 |

### Unit 3 – Defensive security e analisi

| Settimana | Esercizio | Argomento |
|---|---|---|
| Week 9 | [W9L2](Unit3/Week9/W9L2/analisi%20malware.pdf) ([report ANY.RUN](Unit3/Week9/W9L2/Malware%20analysis%20butterflyondesktop.exe%20Malicious%20activity%20_%20ANY.RUN%20-%20Malware%20Sandbox%20Online.pdf)) | Analisi statica e dinamica di butterflyondesktop.exe |
| Week 9 | [W9L3](Unit3/Week9/W9L3/Business%20continuity%20%26%20disaster%20recovery.pdf) | Business continuity: calcolo della perdita annua attesa per asset e scenario |
| Week 9 | [W9L4](Unit3/Week9/W9L4/registri%20windows.png) | Visualizzatore eventi di Windows: log di sicurezza (evento 4798) |
| Week 9 | [W9L5](Unit3/Week9/W9L5/Esercitazione%20Threat%20Intelligence%20%26%20IOC.pdf) ([slide](Unit3/Week9/W9L5/Threat-Intelligence-and-IOC-Analisi-di-una-Cattura-di-Rete.pdf)) | Threat intelligence e IOC da una cattura Wireshark |
| Week 10 | [W10L1](Unit3/Week10/W10L1) | Splunk: forwarder e monitoraggio |
| Week 10 | [W10L2](Unit3/Week10/W10L2/Extra_Wazuh.pdf) · [permessi Linux](Unit3/Week10/W10L2/esercizio%20permessi%20file.png) | Wazuh con agent; permessi dei file con chmod |
| Week 10 | [W10L3](Unit3/Week10/W10L3/screenshot%20esercizio.pdf) | Configurazione di Windows Server (rete, nome, dominio) |
| Week 10 | [W10L4](Unit3/Week10/W10L4/Cloud-Computing-Backup-e-RAID-Fondamenti-per-lIT-Moderno%20%281%29.pdf) | Cloud computing, backup e RAID |
| Week 10 | [W10L5](Unit3/Week10/W10L5/Report%20Creazione%20gruppi%20windows%20server.pdf) | Gruppi e permessi in Windows Server 2022 (vedi Highlights) |
| Week 11 | [Phishing](Unit3/Week11/W11L1/Minaccia%20di%20Phishing.pdf) · [DoS](Unit3/Week11/W11L1/Attacchi%20DoS.pdf) | Identificazione e risposta a una campagna di phishing e a un attacco DoS |
| Week 11 | [W11L2](Unit3/Week11/W11L2/Esplorazione%20registro%20windows.pdf) | Processi, thread, handle e registro di Windows con Sysinternals |
| Week 11 | [Three-way handshake](Unit3/Week11/W11L3/esercizio1.pdf) · [TCP e UDP](Unit3/Week11/W11L3/esercizio2.pdf) | Analisi TCP e UDP con Wireshark |
| Week 11 | [W11L4](Unit3/Week11/W11L4/Analisi%20traffico%20DNS.pdf) | Analisi del traffico DNS |
| Week 11 | [W11L5](Unit3/Week11/W11L5/EsercitazioneW11L5.pdf) | PowerShell, HTTP e HTTPS a confronto, nmap, analisi di una SQL injection in un PCAP |
| Build Week 3 | [Cartella](Unit3/WOLFGUARD%20BW3) | Presentazione, report AdwCleaner, analisi link ANY.RUN, screenshot del buffer overflow |

---

## Strumenti usati

Kali Linux, nmap, gobuster, ffuf, wpscan, Hydra, John the Ripper, Burp Suite, Metasploit, Nessus, sqlmap, Wireshark, tcpdump, Splunk, Wazuh, Security Onion, Kibana, ANY.RUN, PEStudio, CFF Explorer, Procmon, Regshot, Sysinternals, Immunity Debugger, pfSense, Cisco Packet Tracer, Windows Server 2022 / Active Directory, Python.

## Uso etico

Il materiale è stato prodotto a scopo didattico in ambienti di laboratorio. Usare queste tecniche su sistemi senza autorizzazione esplicita del proprietario è illegale.
