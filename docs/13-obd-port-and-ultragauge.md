# OBD port, diagnostics data and UltraGauge setup

Everything official Land Rover documentation says about the Defender's 16-pin diagnostic (OBD) socket — where it is, what is wired to it, and what data can be pulled from it — plus a tailored configuration for an **UltraGauge EM Plus** connected to it.

Vehicle facts are sourced exclusively from the official workshop publications (WSM-8935, the LHD EWDs, the 2011 ERL and the Battery Care Manual), cited inline. UltraGauge device behaviour is sourced from the manufacturer's own documentation (UltraGauge EM Plus User Manual and the UltraGauge MX supplement) — these are device manuals, not vehicle information.

---

## 1. The diagnostic socket

### 1.1 Location and connector

The OBD socket is connector **C0040** — a 16-way black housing, part number **YPC107920** in the **MAIN LH + RH HARNESS**:

- **LHD vehicles:** C0040L, *behind the LH side of the instrument panel* (i.e. under the dash on the driver's side). Source: ERL (JLR 16 25 21_1E), connector C0040L; also [07b-connector-pin-tables.md](07b-connector-pin-tables.md).
- **RHD vehicles:** C0040R, behind the RH side of the instrument panel.

### 1.2 Pin-out (EWD 418-00 *Module Communications Network*, sheet 01 of 01, p. 67 of the LHD EWD 2009 edition; wire data cross-checked against the ERL)

| J1962 pin | Function on this vehicle | Wire (colour, CSA) | Goes to |
|---|---|---|---|
| 4 | Ground (GND) | B, 0.5 | Splice SJ46 → ground distribution (cct 105) |
| 5 | Ground (GND) | B, 0.5 | Splice SJ46 → ground distribution (cct 105) |
| 6 | **High-speed CAN-H** (labelled HS CAN H on the diagram) | GB, 0.5 | SJ6 → ECM C0872-A4 and instrument cluster C1040L-32 |
| 7 | ABS module link | K, 0.5 | ABS module C0504-5 |
| 8 | Alarm ECU link (anti-theft) | OLG, 0.5 | Alarm ECU C0061L-17 (EWD 419-01) |
| 14 | **High-speed CAN-L** (HS CAN L) | UB, 0.5 | SJ5 → ECM C0872-B4 |
| 16 | Battery +12 V | PN, 0.5 | Splice A724 ← **FUSE 30 (10 A)**, central junction box (item 34, "Audio/clock/diagnostic socket", WSM-8935 p. 899) |

Notes:

- The high-speed CAN pair on pins 6/14 is the same bus that links the **ECM**, the **instrument cluster** and the **ABS module** (WSM-8935 §418-00, p. 969: "The diagnostic socket is also connected to the high speed CAN bus and allows the Land Rover approved diagnostic system to interrogate both the ECM and instrument cluster software"). Unfused modules talk on a "pair of twisted wires… CAN high and CAN low" at high speed (p. 969).
- Pins 7 (ABS) and 8 (alarm ECU) carry the Land Rover proprietary module links — a generic OBD-II scan tool does not use them; the Land Rover approved (T4-class) diagnostic system does.
- Battery power at pin 16 is fed through **fuse F30, 10 A** in the central junction box — the first thing to check if a scan tool shows no power (along with the 20-position CJB fuse table, WSM-8935 pp. 897–899).
- The WSM's standing instruction for any electrical diagnosis applies to the OBD connector too: *"Inspect connectors for signs of water ingress, and pins for damage and/or corrosion"* (DTC Index preamble, p. 451) — see [12-water-ingress-rectification.md](12-water-ingress-rectification.md).

---

## 2. What data the port can give you

### 2.1 How the manual expects a scan tool to be used

- The ECM performs self-diagnostic routines and stores fault codes in its memory, accessible with the Land Rover recommended diagnostic tool (WSM-8935 §303-14, p. 588). The ECM also keeps a 'flash' EEPROM that can be externally re-configured with new tune/market data **up to 14 times** (p. 588).
- The **Malfunction Indicator Lamp (MIL)** is driven by the instrument cluster on a high-speed CAN message from the ECM; if it stays on after start or lights while driving, "an on-board diagnostic (OBD) fault which will cause excessive emissions output" is present and must be investigated (§413-01, p. 883).
- The WSM's diagnosis procedures start with: *"Use the approved diagnostic system or a scan tool to retrieve any diagnostic trouble codes (DTCs) before moving onto the DTC index"* (e.g. p. 451).
- **Generic vs approved tools** — the key compatibility note, repeated at every DTC index (p. 451): *"Generic scan tools may not read the codes listed, or may read only 5-digit codes. Match the 5 digits from the scan tool to the first 5 digits of the 7-digit code listed to identify the fault (the last 2 digits give extra information read by the manufacturer-approved diagnostic system)."* An UltraGauge (or any generic OBD-II tool) therefore reads the **first 5 digits** of the vehicle's 7-digit codes.
- The manufacturer-approved system for this vehicle is the **T4** diagnostic system (WSM 100-00) — see [04-troubleshooting-guide.md](04-troubleshooting-guide.md) and [05-general-information-and-safety.md](05-general-information-and-safety.md).

### 2.2 Engine data available over the standard OBD-II interface

The 2.4L Duratorq-TDCi HPCR ECM (§303-14) reads the following sensors, which are the sources behind the standardised OBD-II parameters a generic tool can request (SAE J1979 mode $01). Sensor list from WSM-8935 §303-14 (Description and Operation):

| ECM input (WSM 303-14) | Measures | Standard OBD-II PID | Typical UltraGauge gauge |
|---|---|---|---|
| Crankshaft position (CKP) sensor | Engine speed (square-wave, Hall effect) | $0C Engine RPM | RPM |
| Vehicle speed signal to ECM | Road speed | $0D Vehicle speed | MPH / KPH |
| Cylinder head temperature (CHT) sensor | Cylinder head temp — *this is what a generic tool reports as "coolant temperature"*; the dash ECT gauge is driven by the same data over CAN (§413-01, pp. 882–883) | $05 Engine coolant temp | Coolant Temperature |
| Manifold absolute pressure and temperature (MAPT) sensor | Boost/manifold pressure + intake temp | $0B Intake manifold pressure / $0F Intake air temp | Intake Pressure (MAP), IAT |
| Mass air flow (MAF) sensor | Air mass into the engine | $10 MAF air flow | Mass Airflow |
| Accelerator pedal position (APP) sensor | Driver demand (2 tracks) | $11 Throttle position | Throttle Position |
| Barometric pressure (via ECM) | Atmospheric pressure | $33 Barometric pressure | Barometric Pressure |
| ECM-calculated | Injection timing | $0E Timing advance | Ignition Timing Advance |
| ECM-calculated | Engine load | $04 Calculated load | % Engine Load |
| Fuel rail pressure sensor (WSM DTCs P0190/P0191/P0088/P0089/P1169) | High-pressure common-rail pressure | $23 Fuel rail pressure *(availability on this ECM to verify on the vehicle)* | Fuel Rail Pressure |
| EGR valve (electronically controlled, water-cooled; §303-08) | EGR flow command | $5C/$5E commanded EGR *(verify on vehicle)* | EGR % Flow Commanded |
| — (not a PID) | System voltage at pin 16 | measured directly by the UltraGauge | ECM Battery Voltage |

**Gauges that do NOT exist over the standard OBD-II interface on this vehicle** (important for expectations):

- **Engine oil pressure** — the vehicle has an Engine Oil Pressure (EOP) sensor (§303-14; spec: minimum 1.25 bar at idle, 2.0 bar at 2000 rpm, §303-01 p. 290), and it sets DTC P0520 — but live oil pressure is **not** a standardised OBD-II parameter. Reading it live requires a manufacturer-specific (Ford/LR) PID — an UltraGauge **MX** X-Gauge, a Ford-capable enhanced tool (FORScan-class), or a mechanical/electrical gauge.
- **Exhaust gas temperature** — no EGT sensor is fitted (§303-04B); only aftermarket EGT probes can show it.
- **Gearbox/transfer-case oil temperature** — the MT82 manual gearbox has no temperature sensor in the standard OBD-II parameter set.
- **ABS, alarm and instrument cluster module data** (pins 7 and 8) — generic OBD-II tools do not speak Land Rover's proprietary module protocols; a T4-class tool or a Defender-specific tool is required (see §4 below).

Gauge availability is vehicle-dependent in any case; the UltraGauge displays an error for parameters a vehicle does not support, so verify each gauge on the vehicle (UltraGauge EM Plus User Manual, *Gauges*).

### 2.3 DTC cross-reference — the 5-digit codes a generic tool will show

The WSM lists 137 seven-digit DTCs for this vehicle (all systems). The table below lists the **80 unique 5-digit base codes** extracted from the WSM's DTC indices — this is what a generic scan tool (including the UltraGauge) will display. Full descriptions, possible causes and pinpoint tests are in the WSM DTC Index for each system: engine controls §303-14 (pp. ~601–616), cooling §303-03 (p. 450), etc. **The complete per-code pinpoint data (all 11 DTC indices, 160 unique 7-digit codes / 62 unique 5-digit bases — the exact, fully-rebuilt counts) is now extracted in [20-dtc-pinpoint-tests.md](20-dtc-pinpoint-tests.md); use it for the test steps behind every code below.**

| Code | Description (WSM DTC Index) |
|---|---|
| **Fuel and injectors** | |
| P0088 | Fuel rail/system pressure too high |
| P0089 | Fuel pressure — fuel rail pressure limiting valve |
| P0091 | Fuel pressure — suction control valve circuit low |
| P0092 | Fuel pressure — suction control valve circuit high |
| P0180 | Fuel temperature sensor circuit |
| P0190 | Fuel rail pressure sensor circuit |
| P0191 | Fuel rail pressure sensor range/performance |
| P1169 | Fuel rail pressure (plausibility) |
| P1293 | Injector high side (bank 1) open |
| P1294 | Injector high side (bank 2) open |
| P0200 | Injector circuit (general) |
| P0201/P0202/P0203/P0204 | Injector circuit — cylinders 1–4 |
| P0261/P0264/P0267/P0270 | Injector circuit low — cylinders 1–4 |
| P2147/P2148 | Fuel injector group A circuit low/high |
| P2635 | Fuel pump A low flow/pressure |
| **Turbocharger, EGR and intake** | |
| P0046 | Turbocharger boost control circuit |
| P0069 | Manifold absolute pressure — MAP sensor |
| P0234 | Turbocharger A over-boost |
| P0235 | Turbocharger boost pressure — MAP sensor |
| P0299 | Turbocharger A under-boost |
| P1102/P1103 | Mass air flow (MAF) — intake air path |
| P2562/P2563 | Turbocharger boost control position |
| P0403 | EGR control circuit |
| P0404 | EGR range/performance |
| P1402/P1409 | EGR valve |
| **Engine sensors** | |
| P0016 | Crankshaft/camshaft position correlation |
| P0335 | CKP sensor circuit |
| P0340 | CMP sensor circuit |
| P0100 | Mass or volume air flow circuit |
| P0110 | Intake air temperature sensor circuit |
| P0095 | Intake air temperature sensor 2 |
| P0115 | Engine coolant (CHT) temperature sensor circuit |
| P0120 / P0220 / P2135 | Throttle/pedal position sensor circuits (APP) |
| P2226 | Barometric pressure circuit |
| P0503 | Vehicle speed sensor A intermittent |
| P0520 | Engine oil pressure (EOP) sensor/switch circuit |
| **Electrical, charging and module** | |
| P0562 / P0563 | System voltage low / high |
| P0622 / P0623 / P1246 | Generator field/charge circuit |
| P0615 | Starter relay circuit |
| P0642 / P0643 / P0651 / P1240 | Sensor/reference voltage circuits |
| P0602 | ECM — not programmed |
| P0605 / P0606 / P0666 / P0685 | Internal ECM faults |
| P0610 | Control module — vehicle options (tyre size) |
| P1602 | Immobilizer/engine control module |
| **Driver inputs** | |
| P0571 | Brake switch A circuit |
| P1935 | Brake switch sensor signal |
| P0704 | Clutch switch input circuit |
| **Cooling and HVAC** | |
| P0480 | Fan 1 control circuit |
| P0645 | A/C clutch relay circuit |
| **CAN / communication** | |
| U0001 | High speed CAN bus |
| U0100 | Lost communication with ECM |
| U0155 | Lost communication with instrument cluster |
| U0300 / U0401 | Internal control module — software / invalid data |
| U2100 / U2101 | Initial configuration not complete |
| U3000 | Control module (power supply) |

Code base: WSM-8935 DTC indices (§303-03 p. 451, §303-14 pp. ~601–616 and system DTC indices; 137 seven-digit codes, 80 unique 5-digit bases). Descriptions abbreviated from the WSM tables.

---

## 3. UltraGauge EM Plus — Defender-specific configuration

**What "configuration" means for an UltraGauge:** there is no firmware to flash and no file to upload. All customisation — gauge pages, alarms, calibration, units — is entered through the unit's own menu system (UltraGauge EM Plus User Manual, *Menu structure*: Gauge/Page Menu · Vehicle Setup · Calibration · Alarms). Firmware updates are performed by the manufacturer, not by the user. The steps below are a one-time setup that takes a few minutes in the driver's seat.

### 3.1 Installation

1. Ignition off. Plug the UltraGauge into the OBD socket behind the LH instrument panel (§1.1); pin 16 supplies fused battery power (F30, 10 A) and pins 4/5 ground.
2. The UltraGauge's own inline fuse is in its OBD connector and is not user-replaceable (User Manual, *Fuse Warning*).
3. Route the cable clear of foot controls; the manual's warnings on mounting position and airbags apply.

### 3.2 Vehicle Setup (Menu → Vehicle Setup)

| Setting | Value for this vehicle | Source |
|---|---|---|
| Engine size | **2.4 L** | WSM-8935 §303-01 technical data (2,402 cc), p. 293 |
| Fuel tank size | **70 L** (110 models) / 56 L (90 models) | WSM-8935 §310-01, p. 801 — [11-torques-and-capacities.md](11-torques-and-capacities.md) |
| Units | Metric (L/100 km, °C, km) as preferred | — |
| Fuel type | Diesel | WSM-8935 §303-04A (HPCR diesel) |

### 3.3 Calibration (Menu → Calibration)

1. **Calibrate MPG/Fuel** at the first two full fill-ups — this vehicle has a MAF sensor (§303-14), so the UltraGauge's air-mass-based fuel calculation has a valid input, but diesel consumption must still be calibrated against actual fills.
2. **Calibrate Distance** against motorway milestones/GPS if speedo-reading distance is used.
3. Leave **VE Enable (MAP only)** off unless the MAF gauge shows an error — VE mode is for vehicles without MAF (User Manual, *VE Enable*).
4. Fuel level: use the **Level Sender / Estimate** modes per the User Manual; this vehicle's fuel-level data is not a standardised PID on all tool/vehicle combinations — verify on the vehicle.

### 3.4 Gauge pages (Menu → Gauge/Page Menu)

Recommended layout for this engine (delete gauges that display an error on this vehicle — see §2.2 availability notes):

- **Page 1 — Driving / health watch:** RPM · MPH · Coolant Temperature (CHT) · ECM Battery Voltage · Intake Pressure (MAP) · Intake Air Temp · Instantaneous fuel
- **Page 2 — Troubleshooting:** % Engine Load · Mass Airflow · Throttle Position · Timing Advance · Fuel Rail Pressure (if supported) · EGR % Flow Commanded (if supported) · Barometric Pressure
- **Page 3 — Trip / economy:** Average fuel economy · Gallons/Litres used · Distance · Run time · Distance since codes cleared · Warm-ups since codes cleared

### 3.5 Alarms (Menu → Alarms — every gauge can take a low and a high alarm)

| Alarm | Setting | Basis |
|---|---|---|
| Coolant (CHT) temperature — high | **110 °C** | Dash gauge normal band is 75–115 °C; the red segment begins at 120 °C and the high-ECT warning light is set from ECM CAN data (WSM §413-01, pp. 882–884). 110 °C gives warning before the red band. |
| Engine RPM — high | **3,500 rpm** (suggested) | Rated power is reached at 3,500 rpm (§303-01, p. 293); the ECM's own over-speed protection fades out speed-synchronized functions above the over-speed threshold (§303-14). |
| Engine RPM — low (idle health) | watch for a stable **900 rpm** hot idle | WSM-8935 §303-01 Technical Data: idle speed 900 rpm (p. 293). A wandering idle points to fuel/glow-plug/injector faults — [04-troubleshooting-guide.md](04-troubleshooting-guide.md). |
| Battery voltage — low | **12.5 V engine-off**; a running voltage persistently below ~13 V warrants the charging-system test | Battery Care Manual OCV thresholds: 12.49–12.54 V = recharge required ([09-battery-care.md](09-battery-care.md)). Charging test = voltage under full load at 2000 rpm. Note the smart regulator's set point is calculated by the engine management system (WSM p. 906), so running voltage legitimately varies. |
| Trouble code alarm | **Enabled** | The EM Plus displays the first trouble code during the alarm event (User Manual, *EM Plus features*). This is the "MIL is on — what code is it?" early warning. |
| Speed | to taste | — |

### 3.6 Reading and clearing codes with the UltraGauge

1. When the MIL lights, note it: "Illumination of the MIL indicates there is an on-board diagnostic (OBD) fault which will cause excessive emissions output" (WSM p. 883).
2. Menu → Trouble Codes → read the code(s). **Write them down** before clearing anything.
3. Match the 5-digit code against the table in §2.3 and follow the symptom into [04-troubleshooting-guide.md](04-troubleshooting-guide.md) → the WSM DTC index for pinpoint tests.
4. Clearing codes also resets the readiness monitors (UltraGauge Readiness Status Monitor documentation) — do it only after recording the codes.
5. Limits of a generic tool (WSM p. 451): you get the first 5 digits; the last 2 digits of the 7-digit code, ABS/alarm module faults, live oil pressure, injector balancing and ECM configuration all need the T4-class approved diagnostic system or a Defender-specific tool.

---

## 4. Bluetooth vs wired OBD adapters for troubleshooting

The comparison below is about **how you connect** to the same 16-pin socket — pins 6/14 (CAN) and 16 (power) are used either way, so the *raw* data available over the standard OBD-II interface is the same. The differences are in reliability, and in what the device on the other end can do with the data.

| | **Wired UltraGauge (EM Plus)** | **Bluetooth ELM327-type + phone app** |
|---|---|---|
| Connection | Cable — cannot drop out | BT 4.x link — pairing, dropouts, phone battery |
| Boot / availability | Always on with ignition; instant gauges | App launch + connect each session |
| Live monitoring & alarms while driving | Strong point: continuous, audible/visual alarms | Possible but screen/phone dependent |
| Logging / graphs / data export | Basic trip data; no graphing | Strong point: continuous logging, graphs, CSV export for later analysis |
| Custom/manufacturer PIDs | EM Plus: no (X-Gauges are **MX**-only) | Depends on app: apps with extended/custom PID support can request manufacturer-specific PIDs (the 2.4 Duratorq engine is Ford-derived; PID support must be verified on the vehicle) |
| DTCs | Read/clear generic 5-digit codes; code alarm | Same, plus freeze-frame and (app-dependent) code definitions |
| Power draw | Sleeps with vehicle; negligible quiescent draw | Adapter stays powered from pin 16 when plugged in; remove it or watch the drain (vehicle spec: < 21 mA total quiescent draw, Battery Care Manual) |
| Environment | Dash-mounted, tolerant of dust/heat (−20 to 160 °F per spec) | Phone on the dash in a Defender is a dusty, hot, bumpy place |
| Security | No radio exposure | Cheap cloned ELM327 units have a known history of weak Bluetooth security — buy a reputable brand, don't leave it fitted, don't pair in public with default PINs |
| Beyond-generic capability | Neither reaches the LR proprietary links (OBD pin 7 ABS, pin 8 alarm ECU) | Same — those need a T4-class tool (WSM 100-00) or a Defender-specific diagnostic tool |

**Verdict — which offers more for *troubleshooting*?** A **Bluetooth adapter with a capable phone app**: the ability to log a whole drive, export and compare runs, and (with the right app) request manufacturer-specific PIDs makes it the better *diagnostic* instrument — intermittent faults on a 12-year-old Defender are found in the data, not on a 7-gauge LCD. The **wired UltraGauge is the better *monitor***: always awake, alarm-capable, and reliable as an early-warning system for ECT, voltage and stored codes.

They are complementary rather than competing: leave the UltraGauge plugged in permanently; keep a Bluetooth adapter and a logging app for the occasions you need to dig. Neither replaces the T4-class tool for the vehicle's own procedures — the WSM's pinpoint tests are written around it.

---

## Sources

- WSM-8935 (2010.06): §303-01 (p. 290, 293–294), §303-14 (p. 588, 601–616), §303-03 (p. 450–451), §310-01 (p. 801), §413-01 (pp. 882–884), CJB fuse table (pp. 897–899), generator (p. 906), §418-00 (p. 969).
- EWD LHD, JLR 14 46 21_1E (03 2009): 418-00 Diagnostic socket, p. 67; 419-01 Passive anti-theft.
- ERL, JLR 16 25 21_1E (2011): connector C0040L/C0040R.
- Battery Care Manual (JLR 13 65 10_1E): OCV and quiescent-drain data — [09-battery-care.md](09-battery-care.md).
- UltraGauge EM Plus User Manual v1.03 (ultra-gauge.com) and UltraGauge MX 1.3 supplement (ultra-gauge.com) — device capability and menu structure only.
- Cross-references: [04-troubleshooting-guide.md](04-troubleshooting-guide.md) · [07a-wiring-circuit-extracts.md](07a-wiring-circuit-extracts.md) · [07b-connector-pin-tables.md](07b-connector-pin-tables.md) · [11-torques-and-capacities.md](11-torques-and-capacities.md)
