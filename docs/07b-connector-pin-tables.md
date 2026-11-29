# Connector pin-out tables — Defender (LHD) VIN 412051 > (2011 ERL)

Complete wire-chart (pin-out) tables for the official **Electrical Reference Library (ERL), Defender VIN 412051 >, publication JLR 16 25 21_1E (2011)**. For each connector the ERL gives its location, housing part number, colour, cavity count, harness and the wire chart (cavity, terminal part number, wire cross-section, colour, circuit, destination). **All 303 connectors with wire-chart pages in the publication's text layer are reproduced — 1,687 wire rows.**

Scope notes (honest limits):
- The ERL's printed connector index also lists C0007L, C0007R, C0008, C0009, C0011 and C0029R; their detail pages are image-only in the text layer and are not reproduced here. Read them from the PDF.
- The publication carries Italian-language duplicate pages for C0014 and C0019 (`Connettore:`); the English pages are used here.
- The per-connector **Service Repair Kit** tables (right-hand column of each ERL page) are printed in a wrapped multi-column layout that does not text-extract reliably and are therefore not reproduced. Harness repairs must use the kit tables read directly from the ERL PDF — the EWD's own rule applies: repairs should only be undertaken for connectors where a Service Repair Kit is available.

## How these tables were produced and verified

The ERL PDF was text-extracted with `pdftotext -layout`. Every connector appears **twice** in the publication (screen view and print view); both copies were parsed independently and cross-checked — **all 303 connector charts matched exactly between the two printings**, which rules out extraction errors in the values below. Splice references ("S/JOINT SJxx", "S22", "S1BB17A") sometimes print on the line after the wire row; these were re-joined. Destination tokens from the repair-kit column (part numbers and kit-family names such as 418-116A, MULTILOCK, DS090) were filtered out. An independent verification pass over a 58-connector sample against the raw dump is what drove these fixes.

**Columns** (per the ERL "How to use this publication" section):

* **Cav** — the connector pin (cavity) number. Wires may not be fitted to all cavities.
* **Terminal** — part number of the pin in that cavity ("- " = no terminal, e.g. bare-end or assembly wires).
* **CSA** — cross-sectional area of the wire in mm² ("D" = duplex/core type as printed in the source).
* **Col** — wire colour code (see the colour-code table in 07-electrical-wiring.md).
* **Cct** — the model/option circuit the wire belongs to ("ALL" = all models with the feature); decoded in the index below.
* **Destn** — destination of the wire: a connector number (C####), a splice (S/JOINT SJ##), CTAP, or GND.

## Circuit (Cct) index — as printed in the ERL

| Cct | Model or option | Cct | Model or option |
|---|---|---|---|
| 1 | ABS | 765 | DIM/DIP |
| 9 | ABS LH | 766 | COLD CLIMATE PACK |
| 10 | ABS RH | 766L | COLD CLIMATE PACK |
| 14 | AIRCON | 766R | COLD CLIMATE PACK |
| 14L | AIRCON | 767 | CENTRAL DOOR LOCKING |
| 14R | AIRCON | 767L | CENTRAL DOOR LOCKING |
| 22 | ANTI-THEFT ALARM | 767R | CENTRAL DOOR LOCKING |
| 22L | ANTI-THEFT ALARM | 768L | ALARM/CENTRAL DOOR LOCKING |
| 22R | ANTI-THEFT ALARM | 768R | ALARM/CENTRAL DOOR LOCKING |
| 56 | STARTING & CHARGING K1.8 | 769 | RADIO |
| 95L | WIPERS & WASHERS | 769L | RADIO |
| 95R | WIPERS & WASHERS | 769R | RADIO |
| 107 | HEADLAMP LEVEL (MANUAL) | 770 | 90 PUMA ENGINE |
| 107L | HEADLAMP LEVEL (MANUAL) | 771 | 110 PUMA ENGINE |
| 107R | HEADLAMP LEVEL (MANUAL) | 772 | 130 PUMA ENGINE |
| 109L | HEATED FRONT SCREEN | 828 | BBUS |
| 109R | HEATED FRONT SCREEN | 892 | CDL DRIVER |
| 111 | HEATED REAR SCREEN | 893 | CDL PASSENGER |
| 121 | HIGH MOUNTED STOP | 895 | WINDOW LIFT PASSENGER |
| 139L | LHD VEHICLES | 896 | BASIC |
| 151 | NO ABS | 897 | MILITARY |
| 151L | NO ABS | 898 | B.O. CIVILIAN |
| 151R | NO ABS | 899 | CIVILIAN |
| 153L | NO AIRCONDITIONING | 900 | ULTRASONIC0 TRUCK-CB |
| 153R | NO AIRCONDITIONING | 901 | ULTRASONIC CANTRAIL |
| 192 | REAR SPEAKERS | 902 | 90 CWS |
| 193 | WIPERS & WASHERS REAR | 903 | 110 CWS |
| 200R | RHD VEHICLES | 904 | INTERIOR LAMPS FRONT |
| 247L | WINDOW LIFT | 905 | CDL 90 ST WAGON |
| 247R | WINDOW LIFT | 906 | CDL 110 ST WAGON |
| 248 | WINDOW LIFT FRONT | 907 | CDL 90 HARDTOP |
| 254 | ENGINE MANAGEMENT DIESEL | 908 | CDL 110 HARDTOP |
| 254L | ENGINE MANAGEMENT DIESEL | 909 | CDL 90 HARDTOP SWITCH |
| 254R | ENGINE MANAGEMENT DIESEL | 910 | CDL 110 HARDTOP SWITCH |
| 295 | ALARM SOUNDER | 985 | 110 PUMA ENGINE HCPU |
| 499 | LEGACY ALL CCT | 1053 | HEATED REAR SCREEN NO REAR WASH WIPE |

## Connector index

Quick navigation: connector ID, description and location. Full tables follow.

| Connector | Description | Location | Cavities |
|---|---|---|---|
| C0001 | Turn signal indicator/ hazard warning lamp-Front LH | Front of vehicle - LH side | 2WY |
| C0002 | Turn signal indicator/ hazard warning lamp-Front RH | Front of vehicle - RH side | 2WY |
| C0003 | Horn-LH | Behind LH headlamp | 2WY |
| C0004 | Horn-RH | Behind RH headlamp | 2WY |
| C0012 | Lamp-Side repeater-Front-RH | On the side of the front fender | 2WY |
| C0013 | Lamp-Side repeater-Front-LH | On the side of the front fender | 2WY |
| C0021 | Pump-Washer-Rear screen | Behind LH headlamp | 2WY |
| C0026L | Switch-Brake-fluid level | Rear LH side of engine compartment | 1WY |
| C0026R | Switch-Brake-fluid level | Rear RH side of engine compartment | 1WY |
| C0028L | Switch-Ignition | Behind steering column cowl | 1WY |
| C0028R | Switch-Ignition | Behind steering column cowl | 1WY |
| C0029L | Switch-Brake pedal | Driver footwell | 2WY |
| C0030 | Motor-Wiper-Windscreen | Behind RH side of Instrument panel | 5WY |
| C0030 | Motor-Wiper-Windscreen | Behind LH side of Instrument panel | 5WY |
| C0031L | Switch-Brake-fluid level | Rear LH side of engine compartment | 1WY |
| C0031R | Switch-Brake-fluid level | Rear RH side of engine compartment | 1WY |
| C0034 | Generator | RH side of engine | 1WY |
| C0040L | Diagnostic socket | Behind LH side of Instrument panel | 16WY |
| C0040R | Diagnostic socket | Behind RH side of Instrument panel | 16WY |
| C0041 | Lighting control switch | Underside of steering column | 4WY |
| C0045 | Battery | Beneath LH Front seat | 1WY |
| C0049L | Transponder coil | Behind steering column cowl | 2WY |
| C0049R | Transponder coil | Behind steering column cowl | 2WY |
| C0051 | Switch-Blower motor | Instrument panel-Center | 2WY |
| C0053 | Generator | RH side of engine | 2WY |
| C0056R | Motor-Blower-Front | Rear LH side of engine compartment | 2WY |
| C0057L | ECU-Alarm | Behind LH side of Instrument panel | 12WY |
| C0057R | ECU-Alarm | Behind RH side of Instrument panel | 12WY |
| C0058 | Switch-Blower motor | Instrument panel-Center | 5WY |
| C0061L | ECU-Alarm | Behind LH side of Instrument panel | 26WY |
| C0061R | ECU-Alarm | Behind RH side of Instrument panel | 26WY |
| C0064 | Switch-Fog guard-lamp-Rear | Instrument panel-Center | 5WY |
| C0068L | Resistor-Blower-motor | Rear RH side of engine compartment | 3WY |
| C0068R | Resistor pack | Rear LH side of engine compartment | 3WY |
| C0070 | Motor-Headlamp-levelling-RH | Behind RH headlamp | 3WY |
| C0071 | Motor-Headlamp-levelling-LH | Behind LH headlamp | 3WY |
| C0072 | Switch-Heated-rear screen | Instrument panel-Center | 5WY |
| C0073 | Switch-Washer-Rear screen | Instrument panel-Center | 5WY |
| C0074 | Cigar lighter-Front | Instrument panel-Center | 1WY |
| C0075L | Switch-Brake pedal | Driver footwell | 2WY |
| C0075R | Switch-Brake pedal | Driver footwell | 2WY |
| C0079 | Switch-Wiper-Rear | Instrument panel-Center | 5WY |
| C0089 | Cigar lighter-Front | Instrument panel-Center | 2WY |
| C0090L | Switch-Ignition | Behind steering column cowl | 1WY |
| C0090R | Switch-Ignition | Behind steering column cowl | 1WY |
| C0091 | Switch-Handbrake | Base of handbrake lever | 1WY |
| C0092 | Radio-CD player | Instrument panel-Center | 8WY |
| C0093 | Switch-Headlamp-levelling | Instrument panel-Center | 6WY |
| C0094L | Switch-Ignition | Behind steering column cowl | 1WY |
| C0094R | Switch-Ignition | Behind steering column cowl | 1WY |
| C0096 | Switch-Hazard-warning | Instrument panel-Center | 10WY |
| C0098 | Radio-CD player | Instrument panel-Center | 8WY |
| C0099L | Switch-Ignition | Behind steering column cowl | 1WY |
| C0099R | Switch-Ignition | Behind steering column cowl | 1WY |
| C0100 | Switch-Buckle-Driver | Beneath center of vehicle | 2WY |
| C0104 | Switch-Door-Rear-LH | In LH 'B' post | 1WY |
| C0108 | Switch-Door-Rear-RH | In RH 'B' post | 1WY |
| C0114 | Unit-Fuel Tank | Above fuel tank | 6WY |
| C0115 | Unit-Fuel Tank | Above fuel tank | 6WY |
| C0121 | Tail lamp unit-LH | LH rear of vehicle | 3WY |
| C0123 | Switch-Override-Inertia switch | Rear RH side of engine compartment | 3WY |
| C0124 | Relay-Rear-wiper | Center of taildoor, behind trim panel | 9WY |
| C0125 | Tail lamp unit-RH | RH rear of vehicle | 3WY |
| C0127 | Clutch-Compressor-Air-conditioning (A/C) | RH side of engine | 2WY |
| C0131 | Switch-Heated-front screen | Instrument panel-Center | 5WY |
| C0138 | License plate lamp | Base of 'D' post LH side | 2WY |
| C0139 | License plate lamp | Base of 'D' post LH side | 2WY |
| C0140 | License plate lamp | Base of 'D' post LH side | 1WY |
| C0149 | Sensor-Mass air-flow (MAF) | RH side of engine compartment | 6WY |
| C0162 | Engine harness to main harness | LH side of transfer box | 12WY |
| C0163 | Switch-Reverse-lamp | LH side of gearbox | 2WY |
| C0168 | Sensor-Crankshaft-position (CKP) | RH side of engine |  |
| C0175 | Sensor-Throttle-position (TP) | LH side of engine | 6WY |
| C0176 | Sensor-Camshaft-position (CMP) | LH side of engine | 3WY |
| C0178 | Starter motor | LH side of engine | 1WY |
| C0179 | Starter motor | LH side of engine | 1WY |
| C0187 | Switch-Oil pressure | LH side of engine | 1WY |
| C0189 | ECU-Glow plug | Rear LH side of engine compartment | 1WY |
| C0190 | ECU-Glow plug | Rear LH side of engine compartment | 5WY |
| C0192 | Battery | Beneath LH Front seat | 1WY |
| C0195 | Speed transducer | Rear of transfer box | 3WY |
| C0232 | Clock-Analogue | Instrument panel-Center | 6WY |
| C0237 | Heated seat-LH | Beneath front seat | 2WY |
| C0242 | Switch-Window-Front-RH | Instrument panel-Center | 6WY |
| C0247 | Heated windshield | Instrument panel-left-upper | 1WY |
| C0249 | Switch-Heater-Seat-RH | Instrument panel-Center | 5WY |
| C0250 | Switch-Heater-Seat-LH | Instrument panel-Center | 5WY |
| C0259 | Roof harness to main harness | Headlining - Front RH side | 10WY |
| C0266L | Switch-Door-LH | LH 'A' post | 1WY |
| C0266R | Switch-Door-LH | LH 'A' post | 1WY |
| C0272 | Throttle-EGR-Inlet | LH side of engine | 6WY |
| C0275 | Switch pack-Air-conditioning (A/C) | Instrument panel-Center | 5WY |
| C0278 | Switch-Wash/wipe-Windscreen | Underside of steering column | 6WY |
| C0280A | Fan-Condenser | In front of the radiator | 2WY |
| C0282L | Relay-Headlamp | Behind LH side of Instrument panel | 5WY |
| C0282R | Relay-Headlamp | Behind RH side of Instrument panel | 5WY |
| C0285 | Header | Behind center of Instrument panel | 20WY |
| C0286 | Header | Behind center of Instrument panel | 20WY |
| C0287 | Header | Behind center of Instrument panel | 20WY |
| C0288 | Header | Behind center of Instrument panel | 20WY |
| C0289 | Header | Behind center of Instrument panel | 20WY |
| C0303L | ECU-Delay-Windscreen-wiper | Behind LH side of Instrument panel | 9WY |
| C0303R | ECU-Delay-Windscreen-wiper | Behind RH side of Instrument panel | 9WY |
| C0306 | Differential lock unit | Top of transfer box | 2WY |
| C0308 | Rear Speaker-RH | Behind RH rear trim panel | 1WY |
| C0309 | Rear Speaker-RH | Behind RH rear trim panel | 1WY |
| C0310 | Rear Speaker-LH | Base of 'D' post LH side | 1WY |
| C0311 | Rear Speaker-LH | Base of 'D' post LH side | 1WY |
| C0321 | Switch-Window-Front-LH | Instrument panel-Center | 6WY |
| C0322 | Passenger door harness to main harness | RH 'A' post | 2WY |
| C0326 | Motor-Window-Front | Behind front door trim panel | 2WY |
| C0327 | Motor-Central door-locking-Passenger | Behind passenger door trim panel | 2WY |
| C0336 | Driver door harness to main harness | RH 'A' post | 4WY |
| C0338 | Driver door harness to main harness | RH 'A' post | 2WY |
| C0340 | Front Speaker-LH | Instrument panel-left-lower | 1WY |
| C0342 | Motor-Central door-locking-Driver | Behind driver door trim panel | 4WY |
| C0355 | Lamp-Interior-Front | Front of headlining in the center | 3WY |
| C0356 | Lamp-Interior-Rear | Rear of headlining | 3WY |
| C0357 | Lamp-Interior-Rear | Rear of headlining | 3WY |
| C0359 | Sensor-Ultrasonic | Behind headlining top of RH 'B' post | 4WY |
| C0361 | Earth-Radio | Behind center of Instrument panel | 1WY |
| C0369 | Front Speaker-RH | Instrument panel-right-lower | 1WY |
| C0376 | Main harness to chassis harness | Beneath RH Front seat | 24WY |
| C0381 | Heated rear window (HRW) | Rear screen - lower | 1WY |
| C0382 | Heated rear window (HRW) | Rear screen - lower | 1WY |
| C0388 | Motor-Wiper-Rear screen | Center of taildoor, behind trim panel | 2WY |
| C0390 | Chassis harness to main harness | Beneath RH Front seat | 24WY |
| C0411 | Engine control-module (ECM) | Rear RH side of engine compartment | 48WY |
| C0434 | Earth-ABS modulator | Rear RH side of engine compartment | 1WY |
| C0448 | Main harness to engine harness | LH side of transfer box | 12WY |
| C0459 | Main harness to front door harness | LH 'A' post | 4WY |
| C0460 | Main harness to door harness | RH 'A' post | 4WY |
| C0461 | Main harness to front door harness | LH 'A' post | 2WY |
| C0462 | Door harness to main harness | RH 'A' post | 2WY |
| C0463L | Main harness to passenger door harness | LH 'A' post | 2WY |
| C0463R | Main harness to passenger door harness | LH 'A' post | 2WY |
| C0464 | Main harness to door harness | RH 'A' post | 2WY |
| C0476 | Glow plug | LH side of engine |  |
| C0477 | Glow plug | LH side of engine |  |
| C0478 | Glow plug | LH side of engine |  |
| C0479 | Glow plug | LH side of engine |  |
| C0488 | Main harness to roof harness | Headlining - Front RH side | 10WY |
| C0489 | Tail lamp unit-RH | RH rear of vehicle | 3WY |
| C0490 | Tail lamp unit-LH | LH rear of vehicle | 3WY |
| C0499 | Trailer pick-up | Behind towing bracket | 7WY |
| C0501L | Modulator-ABS | Rear LH side of engine compartment | 38WY |
| C0501R | Modulator-ABS | Rear RH side of engine compartment | 38WY |
| C0502 | Wheel speed Sensor-Rear-LH | RH side of transfer box | 2WY |
| C0503 | Wheel speed Sensor-Rear-RH | RH side of transfer box | 2WY |
| C0516L | Wheel speed Sensor-Front-LH | LH side of engine compartment | 2WY |
| C0516R | Wheel speed Sensor-Front-LH | LH side of engine compartment | 2WY |
| C0517 | Wheel speed Sensor-Front-RH | RH side of engine compartment | 2WY |
| C0520 | Unit-Sounder-Alarm | Behind LH headlamp | 2WY |
| C0522 | Fuel injector-No.1 | Top of engine | 2WY |
| C0523 | Fuel injector-No.2 | Top of engine | 2WY |
| C0524 | Fuel injector-No.3 | Top of engine | 2WY |
| C0525 | Fuel injector-No.4 | Top of engine | 2WY |
| C0530 | Front Tweeter-LH | Instrument panel-left-upper | 3WY |
| C0531 | Front Tweeter-RH | Instrument panel-right-upper | 3WY |
| C0536L | Relay-Hazard-warning | Behind LH side of Instrument panel | 9WY |
| C0536R | Relay-Hazard-warning | Behind RH side of Instrument panel | 9WY |
| C0537 | Lamp-Side-Front-RH | Front of vehicle - RH side | 2WY |
| C0538 | Lamp-Side-Front-LH | Front of vehicle - LH side | 2WY |
| C0543 | ECU-Lamp-Fog-guard-Rear | Beneath RH Front seat | 4WY |
| C0550 | Header-Earth | Behind center of Instrument panel | 10WY |
| C0556 | Ground point | Rear LH side of engine compartment | 1WY |
| C0557 | Ground point | RH side of transfer box | 1WY |
| C0558 | Ground point | RH side of transfer box | 1WY |
| C0559 | Ground point | Rear LH side of engine compartment | 1WY |
| C0564 | Ground point | RH side of transfer box | 1WY |
| C0565 | Ground point | RH side of transfer box | 1WY |
| C0570B | Junction box-Battery | Beneath RH Front seat | ?WY |
| C0570C | Junction box-Battery | Beneath RH Front seat | ?WY |
| C0570D | Junction box-Battery | Beneath RH Front seat | ?WY |
| C0570E | Junction box-Battery | Beneath RH Front seat | ?WY |
| C0570F | Junction box-Battery | Beneath RH Front seat | ?WY |
| C0570G | Junction box-Battery | Beneath RH Front seat | ?WY |
| C0570H | Junction box-Battery | Beneath RH Front seat | ?WY |
| C0570J | Junction box-Battery | Beneath RH Front seat | ?WY |
| C0580L | Junction box-Central | Behind LH side of Instrument panel | 20WY |
| C0580R | Junction box-Central | Behind RH side of Instrument panel | 20WY |
| C0581L | Junction box-Central | Behind LH side of Instrument panel | 20WY |
| C0581R | Junction box-Central | Behind RH side of Instrument panel | 20WY |
| C0582L | Junction box-Central | Behind LH side of Instrument panel | 20WY |
| C0582R | Junction box-Central | Behind RH side of Instrument panel | 20WY |
| C0615 | Switch-Luggage compartment-Tail door | Base of 'D' post RH side | 1WY |
| C0617 | Motor-Lock-Tail door | Center of taildoor, behind trim panel | 2WY |
| C0632 | Junction box-Battery | Beneath RH Front seat | 1WY |
| C0666 | Sounder-Battery backed | Behind LH headlamp | 4WY |
| C0667L | Switch-Clutch pedal | Rear LH side of engine compartment | 2WY |
| C0667R | Switch-Clutch pedal | Rear RH side of engine compartment | 2WY |
| C0685 | Switch-Transmision-High-Low | Top of transfer box | 3WY |
| C0704 | Chassis harness to tail door harness | Base of 'D' post RH side | 6WY |
| C0718 | Trailer harness to chassis harness | Below RH rear wheelarch | 9WY |
| C0719 | Sensor-Ultrasonic | Behind headlining top of RH 'B' post | 4WY |
| C0731L | Relay-Sounder-Alarm | Behind LH side of Instrument panel | 5WY |
| C0731R | Relay-Sounder-Alarm | Behind RH side of Instrument panel | 5WY |
| C0751 | Seat link harness to main harness | Beneath LH Front seat | 2WY |
| C0787 | Sensor-Position-Accelerator pedal | Beneath footwell carpet - RH side | 10WY |
| C0807 | Ground point | Rear RH side of engine compartment | 1WY |
| C0809 | Ground point | Rear RH side of engine compartment | 1WY |
| C0823 | Starter motor | Lower rear of engine - LH side | 1WY |
| C0832 | Lamp-High mounted stop | Rear screen - lower | 1WY |
| C0837 | Turn signal indicator/ hazard flasher lamp-Rear-RH | RH rear of vehicle | 2WY |
| C0872 | Engine control-module (ECM) | Rear RH side of engine compartment | 53WY |
| C0928 | Turn signal indicator/ hazard flasher lamp-Rear-LH | LH rear of vehicle | 2WY |
| C0929 | Chassis harness to trailer harness | Below RH rear wheelarch | 9WY |
| C0994L | Relay-Heated front-screen | Behind LH side of Instrument panel | 5WY |
| C0994R | Relay-Heated front-screen | Behind RH side of Instrument panel | 5WY |
| C1040L | Instrument cluster | Behind instrument cluster | 32WY |
| C1040R | Instrument cluster | Behind instrument cluster | 32WY |
| C1042 | Switch-Column | Underside of steering column | 8WY |
| C1082 | Lighting control switch | Underside of steering column | 4WY |
| C1102 | Tail door harness to chassis harness | Base of 'D' post RH side | 6WY |
| C1105 | Switch-Park-Rear wiper | Center of taildoor, behind trim panel | 3WY |
| C1136 | Aerial | Behind RH side of Instrument panel | 1WY |
| C1209 | Lamp-Interior-Rear | Rear of headlining | 1WY |
| C1210 | Lamp-Interior-Front | Front of headlining in the center | 1WY |
| C1264L | Main harness to LH fender harness | Rear LH side of engine compartment | 14WY |
| C1264R | Main harness to LH fender harness | Rear LH side of engine compartment | 14WY |
| C1265 | LH fender harness to main harness | Rear LH side of engine compartment | 14WY |
| C1266 | Main harness to RH fender harness | Rear RH side of engine compartment | 10WY |
| C1267 | RH fender harness to main harness | Rear RH side of engine compartment | 10WY |
| C1305 | Chassis harness to trailer harness | Below RH rear wheelarch | 9WY |
| C1398 | Ground point | Behind center of Instrument panel | 1WY |
| C1401 | Main harness to link harness | Beneath LH Front seat | 2WY |
| C1403 | Main harness to link harness | Beneath RH Front seat | 2WY |
| C1412 | Ground point | RH side of transfer box | 1WY |
| C1413 | Ground point | RH side of transfer box | 1WY |
| C1492 | Front Speaker-LH | Instrument panel-left-lower | 1WY |
| C1510 | Main harness to front wash/wipe harness | Behind RH side of Instrument panel | 6WY |
| C1511 | Front wash/wipe harness to main harness | Behind RH side of Instrument panel | 6WY |
| C1558 | Sensor-Temperature and Manifold-Absolute Pressure (TMAP) | LH side of engine | 4WY |
| C1559 | Sensor-Heated-oxygen (HO2S) | RH side of engine compartment | 6WY |
| C1577 | Front Speaker-RH | Instrument panel-right-lower | 1WY |
| C1582 | Aerial | Behind LH side of Instrument panel | 1WY |
| C1589 | Sensor-Position-Accelerator pedal | Beneath footwell carpet - LH side | 10WY |
| C1624L | Unit-Timer-Heated-front screen | Behind LH side of Instrument panel | 9WY |
| C1624R | Unit-Timer-Heated-front screen | Behind RH side of Instrument panel | 9WY |
| C1641 | Battery | Beneath LH Front seat | 1WY |
| C1656L | Sensor-Yaw Rate | Behind LH side of Instrument panel | 4WY |
| C1656R | Sensor-Yaw Rate | Behind LH side of Instrument panel | 4WY |
| C1661 | Ground point | Lower LH front of engine compartment | 1WY |
| C1671 | Switch-Thermostatic | Behind center of Instrument panel | 3WY |
| C1739 | Switch-Column | Underside of steering column | 8WY |
| C1740 | Switch-Wash/wipe-Windscreen | Underside of steering column | 6WY |
| C1741 | Switch-Fog guard-lamp-Rear | Instrument panel-Center | 5WY |
| C1745 | Turn signal indicator/ hazard flasher lamp-Rear-LH | LH rear of vehicle | 2WY |
| C1756 | Turn signal indicator/ hazard flasher lamp-Rear-RH | RH rear of vehicle | 2WY |
| C1759 | Chassis harness to main harness | Beneath RH Front seat | 24WY |
| C1763 | Chassis harness to main harness | Beneath RH Front seat | 24WY |
| C1947 | Ground point | Rear LH side of engine compartment | 1WY |
| C1964 | Ground point | Rear LH side of engine compartment | 1WY |
| C1964 | Ground point | RH side of transfer box | 1WY |
| C1967 | Ground point | RH side of transfer box | 1WY |
| C1968 | Ground point | RH side of transfer box | 1WY |
| C1984 | Motor-Lock-Tail door | Base of 'D' post RH side | 2WY |
| C1986 | Rear interior lamp harness to tailgate harness | Base of 'D' post RH side | 2WY |
| C1988 | Tailgate harness to interior lamp harness | Base of 'D' post RH side | 2WY |
| C1989 | Main harness to rear door link harness | In RH 'B' post | 2WY |
| C1990 | Rear door link harness to main harness | In LH 'B' post | 2WY |
| C1991 | Lamp-Interior-Rear | Rear of headlining | 1WY |
| C1992 | Switch-Luggage compartment-Tail door | Base of 'D' post RH side | 1WY |
| C1993 | Switch-Luggage compartment-Tail door | Base of 'D' post RH side | 1WY |
| C1994 | Switch-Luggage compartment-Tail door | Base of 'D' post RH side | 1WY |
| C1996 | Motor-Central door locking-Rear | Behind rear door trim panel | 2WY |
| C2004 | Main harness to rear door link harness | Beneath RH Front seat | 3WY |
| C2005 | Rear door link harness to main harness | Beneath RH Front seat | 3WY |
| C2006 | Heated windshield | Instrument panel-right-upper | 1WY |
| C2007 | Switch-Door-RH | RH 'A' post | 1WY |
| C2008 | Main harness to rear door link harness | In LH 'B' post | 2WY |
| C2119 | Lamp-Fog-reverse-RH | RH rear of vehicle | 2WY |
| C2120 | Lamp-Fog-reverse-RH | RH rear of vehicle | 2WY |
| C2121 | Lamp-Fog-reverse-LH | LH rear of vehicle | 2WY |
| C2122 | Lamp-Fog-reverse-LH | LH rear of vehicle | 2WY |
| C2251 | Fuel rail temperature sensor | LH side of engine |  |
| C2256 | Sensor Engine Coolant Temperature(ECT) | Front LH side of engine compartment | 2WY |
| C2257 | Sensor-Oil temperature-level | RH side of engine | 3WY |
| C2467 | Sensor-Pressure-Fuel rail | Top of engine - LH side | 3WY |
| C2518 | Engine control-module (ECM) | Rear RH side of engine compartment | 53WY |
| C2519 | Actuator-Vane VGT | RH side of engine | 5WY |
| C2583 | Engine harness to glow plug harness | Top of engine - LH side |  |
| C2741 | Sensor-Differential pressure | Rear RH side of engine compartment | 3WY |
| C2870L | Sensor-Temperature-Air charge | LH side of engine compartment | 2WY |
| C2870R | Sensor-Temperature-Air charge | LH side of engine compartment | 2WY |
| C3307 | Earth-Gearbox | LH side of gearbox | 1WY |
| C3355 | Glow plug harness to engine harness | LH side of engine |  |
| C3356 | Valve-Control-Fuel volume | LH side of engine |  |
| C3416L | Relay-Window-lift | Behind LH side of Instrument panel | 5WY |
| C3416R | Relay-Window-lift | Behind RH side of Instrument panel | 5WY |
| C3565 | Heater-Engine breather pipe | RH side of engine compartment | 2WY |
| C3690 | Sensor-Pressure-Air Conditioning | Rear LH side of engine compartment | 3WY |
| C3691 | Sensor-Temperature-Exhaust gas-1 | Above gearbox | 3WY |
| C3692 | Sensor-Temperature-Exhaust gas-2 | Above gearbox | 2WY |
| C3693 | Sensor-Temperature-Exhaust gas-3 | Above gearbox | 2WY |
| C3762 | Main harness to engine compartment harness | Beneath RH Front seat | 4WY |
| C3763 | Engine compartment harness to main harness | Beneath RH Front seat | 4WY |
| C3764 | Main harness to engine compartment harness | Beneath RH Front seat | 8WY |
| C3765 | Engine compartment harness to main harness | Beneath RH Front seat | 8WY |
| C3766 | Main harness to engine compartment harness | Beneath RH Front seat | 24WY |
| C3767 | Engine compartment harness to main harness | Beneath RH Front seat | 24WY |
| C3768 | Main harness to engine compartment harness | Beneath RH Front seat | 4WY |
| C3769 | Engine compartment harness to main harness | Beneath RH Front seat | 4WY |

---

## Pin-out tables

<!-- connector group C0xx -->

### C0001 — Turn signal indicator/ hazard warning lamp-Front LH

- **Location:** Front of vehicle - LH side
- **Housing part no.:** YPC10070 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** WING LH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10062 | 0.5D | B | 499 (LEGACY ALL CCT) | CTAP |
| 2 | AFU3802 | 0.75D | GR | 499 (LEGACY ALL CCT) | C1265 |

### C0002 — Turn signal indicator/ hazard warning lamp-Front RH

- **Location:** Front of vehicle - RH side
- **Housing part no.:** YPC10070 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** WING RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 1.0D | B | 107 (HEADLAMP LEVEL (MANUAL)) | CTAP |
| 1 | AFU3802 | 1.0D | B | 896 (BASIC) | CTAP |
| 1 | YPL10062 | 0.5D | B | 897 (MILITARY) | CTAP |
| 1 | AFU3802 | 1.0D | B | 898 (B.O. CIVILIAN) | CTAP |
| 2 | AFU3802 | 0.75D | GW | 499 (LEGACY ALL CCT) | C1267 |

### C0003 — Horn-LH

- **Location:** Behind LH headlamp
- **Housing part no.:** YPC110600 | **Colour:** WATERBLUE | **Cavities:** 2WY
- **Harness:** WING LH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101510 | 0.75D | B | 896 (BASIC) | C0013 |
| 2 | YPL101510 | 0.75D | PB | 896 (BASIC) | C1265 |

### C0004 — Horn-RH

- **Location:** Behind RH headlamp
- **Housing part no.:** YPC110600 | **Colour:** WATERBLUE | **Cavities:** 2WY
- **Harness:** WING RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101510 | 0.75D | B | 107 (HEADLAMP LEVEL (MANUAL)) | C0012 |
| 1 | YPL101510 | 0.75D | B | 896 (BASIC) | C0012 |
| 1 | YPL101510 | 0.75D | B | 898 (B.O. CIVILIAN) | C0012 |
| 2 | YPL101510 | 0.75D | PB | 899 (CIVILIAN) | C1267 |

### C0012 — Lamp-Side repeater-Front-RH

- **Location:** On the side of the front fender
- **Housing part no.:** YPC500360 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** WING RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101510 | 0.75D | GW | 499 (LEGACY ALL CCT) | CTAP |
| 2 | YPL101510 | 0.75D | B | 107 (HEADLAMP LEVEL (MANUAL)) | C0004 |
| 2 | YPL101510 | 0.75D | B | 896 (BASIC) | C0004 |
| 2 | YPL101500 | 0.5D | B | 897 (MILITARY) | CTAP |
| 2 | YPL101510 | 0.75D | B | 898 (B.O. CIVILIAN) | C0004 |

### C0013 — Lamp-Side repeater-Front-LH

- **Location:** On the side of the front fender
- **Housing part no.:** YPC500360 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** WING LH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101510 | 0.75D | GR | 499 (LEGACY ALL CCT) | CTAP |
| 2 | YPL101510 | 0.75D | B | 896 (BASIC) | C0003 |
| 2 | YPL101510 | 0.75D | B | 897 (MILITARY) | C1873 |

### C0021 — Pump-Washer-Rear screen

- **Location:** Behind LH headlamp
- **Housing part no.:** YPC10070 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** WING LH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10062 | 0.5D | B | 499 (LEGACY ALL CCT) | CTAP |
| 2 | YPL10062 | 0.5D | BLG | 499 (LEGACY ALL CCT) | C1265 |

### C0026L — Switch-Brake-fluid level

- **Location:** Rear LH side of engine compartment — LHD condition illustrated
- **Housing part no.:** ADU8339 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5D | BW | 139L (LHD VEHICLES) | C0288 |

### C0026R — Switch-Brake-fluid level

- **Location:** Rear RH side of engine compartment — RHD condition illustrated
- **Housing part no.:** ADU8339 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5D | BW | 200R (RHD VEHICLES) | C0288 |

### C0028L — Switch-Ignition

- **Location:** Behind steering column cowl
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10096 | 6.0D | NW | 139L (LHD VEHICLES) | C3762 |

### C0028R — Switch-Ignition

- **Location:** Behind steering column cowl
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10096 | 6.0D | NW | 200R (RHD VEHICLES) | C3762 |

### C0029L — Switch-Brake pedal

- **Location:** Driver footwell
- **Housing part no.:** YPC10225 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10036 | 0.5D | B | 139L (LHD VEHICLES) | S/JOINT SJ18 |
| 2 | YPL10036 | 0.5D | BR | 139L (LHD VEHICLES) | C0872 |

### C0030 — Motor-Wiper-Windscreen

- **Location:** Behind RH side of Instrument panel
- **Housing part no.:** 13H4576 | **Colour:** LIGHT GREY | **Cavities:** 5WY
- **Harness:** WIPER MOTOR LINK-LH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101300 | 1.0D | B | 499 (LEGACY ALL CCT) | C1511 |
| 2 | YPL101300 | 1.0D | NLG | 499 (LEGACY ALL CCT) | C1511 |
| 3 | YPL101300 | 1.0D | ULG | 499 (LEGACY ALL CCT) | C1511 |
| 4 | BHA4980 | 1.5D | WG | 499 (LEGACY ALL CCT) | C1511 |
| 5 | YPL101300 | 1.0D | RLG | 499 (LEGACY ALL CCT) | C1511 |

### C0030 — Motor-Wiper-Windscreen

- **Location:** Behind LH side of Instrument panel
- **Housing part no.:** 13H4576 | **Colour:** LIGHT GREY | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | BHA4980 | 2.0D | B | 200R (RHD VEHICLES) | C0289 |
| 2 | BHA4980 | 2.0D | NLG | 200R (RHD VEHICLES) | C0303R |
| 3 | BHA4980 | 2.0D | ULG | 200R (RHD VEHICLES) | C0278 |
| 4 | BHA4980 | 2.0D | WG | 200R (RHD VEHICLES) | S/JOINT SJ32 |
| 5 | BHA4980 | 2.0D | RLG | 200R (RHD VEHICLES) | C0278 |

### C0031L — Switch-Brake-fluid level

- **Location:** Rear LH side of engine compartment — LHD condition illustrated
- **Housing part no.:** ADU8339 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5D | B | 139L (LHD VEHICLES) | C0289 |

### C0031R — Switch-Brake-fluid level

- **Location:** Rear RH side of engine compartment — RHD condition illustrated
- **Housing part no.:** ADU8339 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5D | B | 200R (RHD VEHICLES) | C0289 |

### C0034 — Generator

- **Location:** RH side of engine
- **Housing part no.:** YPG900220 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 25.0 | R | 254 (ENGINE MANAGEMENT DIESEL) | C0178 |

### C0040L — Diagnostic socket

- **Location:** Behind LH side of Instrument panel — LHD condition illustrated
- **Housing part no.:** YPC107920 | **Colour:** BLACK | **Cavities:** 16WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 4 | YPL10108 | 0.5D | B | 139L (LHD VEHICLES) | S/JOINT SJ46 |
| 5 | YPL10108 | 0.5D | B | 139L (LHD VEHICLES) | S/JOINT SJ46 |
| 6 | YPL10108 | 0.5D | UB | 151L (NO ABS) | S/JOINT SJ6 |
| 6 | YPL10108 | 0.5D | UB | 9 (ABS LH) | S/JOINT SJ6 |
| 8 | YPL10108 | 0.5D | OLG | 22L (ANTI-THEFT ALARM) | C0061L |
| 14 | YPL10108 | 0.5D | GB | 151L (NO ABS) | S/JOINT SJ5 |
| 14 | YPL10108 | 0.5D | GB | 9 (ABS LH) | S/JOINT SJ5 |
| 16 | YPL10108 | 0.5D | PN | 22L (ANTI-THEFT ALARM) | C0287 |

### C0040R — Diagnostic socket

- **Location:** Behind RH side of Instrument panel — RHD condition illustrated
- **Housing part no.:** YPC107920 | **Colour:** BLACK | **Cavities:** 16WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 4 | YPL10108 | 0.5D | B | 200R (RHD VEHICLES) | S/JOINT SJ66 |
| 5 | YPL10108 | 0.5D | B | 200R (RHD VEHICLES) | S/JOINT SJ66 |
| 6 | YPL10108 | 0.5D | UB | 151R (NO ABS) | S/JOINT SJ9 |
| 6 | YPL10108 | 0.5D | UB | 10 (ABS RH) | S/JOINT SJ9 |
| 8 | YPL10108 | 0.5D | OLG | 22R (ANTI-THEFT ALARM) | C0061R |
| 14 | YPL10108 | 0.5D | GB | 151R (NO ABS) | S/JOINT SJ10 |
| 14 | YPL10108 | 0.5D | GB | 10 (ABS RH) | S/JOINT SJ10 |
| 16 | YPL10108 | 0.5D | PN | 22R (ANTI-THEFT ALARM) | C0287 |

### C0041 — Lighting control switch

- **Location:** Underside of steering column
- **Housing part no.:** AFU3855 | **Colour:** NATURAL | **Cavities:** 4WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3725 | 2.5D | NU | 200R (RHD VEHICLES) | C3764 |
| 2 | AFU3567 | 1.5D | R | 200R (RHD VEHICLES) | C0581R |
| 4 | AFU3725 | 2.5D | U | 200R (RHD VEHICLES) | C3764 |

### C0045 — Battery

- **Location:** Beneath LH Front seat
- **Housing part no.:** YPG800610 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** BATTERY NEGATIVE HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 50.0D | B | 499 (LEGACY ALL CCT) | C1661 |

### C0049L — Transponder coil

- **Location:** Behind steering column cowl
- **Housing part no.:** YPC10069 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10062 | 0.5D | OG | 22L (ANTI-THEFT ALARM) | C0057L |
| 2 | YPL10062 | 0.5D | OP | 22L (ANTI-THEFT ALARM) | C0057L |

### C0049R — Transponder coil

- **Location:** Behind steering column cowl
- **Housing part no.:** YPC10069 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10062 | 0.5D | OG | 22R (ANTI-THEFT ALARM) | C0057R |
| 2 | YPL10062 | 0.5D | OP | 22R (ANTI-THEFT ALARM) | C0057R |

### C0051 — Switch-Blower motor

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC802860 | **Colour:** NATURAL | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3752 | 0.5D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ13 |
| 2 | AFU3752 | 0.5D | RO | 499 (LEGACY ALL CCT) | S/JOINT SJ68 |

### C0053 — Generator

- **Location:** RH side of engine
- **Housing part no.:** YPC913000 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL102200 | 0.5 | G | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |

### C0056R — Motor-Blower-Front

- **Location:** Rear LH side of engine compartment
- **Housing part no.:** YPC900890 | **Colour:** DARK GREY | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ900040 | 2.5D | NR | 200R (RHD VEHICLES) | S/JOINT SJ25 |
| 2 | YPJ900040 | 2.5D | O | 200R (RHD VEHICLES) | C0582R |

### C0057L — ECU-Alarm

- **Location:** Behind LH side of Instrument panel — LHD condition illustrated
- **Housing part no.:** YPC10531 | **Colour:** GREEN | **Cavities:** 12WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3752 | 0.5D | GW | 139L (LHD VEHICLES) | C0287 |
| 2 | AFU3753 | 1.0D | O | 767L (CENTRAL DOOR LOCKING) | S/JOINT SJ77 |
| 3 | AFU3753 | 1.0D | K | 767L (CENTRAL DOOR LOCKING) | S/JOINT SJ78 |
| 4 | AFU3752 | 0.5D | K | 22L (ANTI-THEFT ALARM) | C1040L |
| 5 | AFU3752 | 0.5D | OW | 22L (ANTI-THEFT ALARM) | C0286 |
| 6 | AFU3752 | 0.5D | GR | 22L (ANTI-THEFT ALARM) | C0287 |
| 7 | AFU3752 | 0.5D | OG | 22L (ANTI-THEFT ALARM) | C0049L |
| 8 | AFU3753 | 1.0D | PN | 139L (LHD VEHICLES) | S/JOINT SJ77A |
| 11 | AFU3753 | 1.0D | B | 768L (ALARM/CENTRAL DOOR LOCKING) | C0807 |
| 12 | AFU3752 | 0.5D | OP | 22L (ANTI-THEFT ALARM) | C0049L |

### C0057R — ECU-Alarm

- **Location:** Behind RH side of Instrument panel — RHD condition illustrated
- **Housing part no.:** YPC10531 | **Colour:** GREEN | **Cavities:** 12WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3752 | 0.5D | GW | 22R (ANTI-THEFT ALARM) | C0287 |
| 2 | AFU3753 | 0.75D | O | 767R (CENTRAL DOOR LOCKING) | S/JOINT SJ77 |
| 3 | AFU3753 | 0.75D | K | 767R (CENTRAL DOOR LOCKING) | S/JOINT SJ78 |
| 4 | AFU3752 | 0.5D | K | 22R (ANTI-THEFT ALARM) | C1040R |
| 5 | AFU3752 | 0.5D | OW | 22R (ANTI-THEFT ALARM) | C0286 |
| 6 | AFU3752 | 0.5D | GR | 22R (ANTI-THEFT ALARM) | C0287 |
| 7 | AFU3752 | 0.5D | OG | 22R (ANTI-THEFT ALARM) | C0049R |
| 8 | AFU3753 | 1.0D | PN | 200R (RHD VEHICLES) | S/JOINT SJ126 |
| 11 | AFU3753 | 1.0D | B | 768R (ALARM/CENTRAL DOOR LOCKING) | C0807 |
| 12 | AFU3752 | 0.5D | OP | 22R (ANTI-THEFT ALARM) | C0049R |

### C0058 — Switch-Blower motor

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC802720 | **Colour:** DARK GREY | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL801750 | 2.0D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ13 |
| 2 | YPL801740 | 1.0D | NR | 14L (AIRCON) | S/JOINT SJ26 |
| 2 | YPL801740 | 1.0D | NR | 14R (AIRCON) | S/JOINT SJ27 |
| 2 | YPL801740 | 1.0D | U | 153R (NO AIRCONDITIONING) | C0068R |
| 2 | YPL801740 | 1.0D | U | 153L (NO AIRCONDITIONING) | C0068L |
| 4 | YPL801750 | 1.5D | BN | 139L (LHD VEHICLES) | C0068L |
| 4 | YPL801750 | 1.5D | BN | 200R (RHD VEHICLES) | C0068R |
| 5 | YPL801750 | 2.5D | NR | 139L (LHD VEHICLES) | S/JOINT SJ24 |
| 5 | YPL801750 | 2.5D | NR | 200R (RHD VEHICLES) | S/JOINT SJ25 |

### C0061L — ECU-Alarm

- **Location:** Behind LH side of Instrument panel — LHD condition illustrated
- **Housing part no.:** YPC110050 | **Colour:** GREY | **Cavities:** 26WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3752 | 0.5D | PW | 22L (ANTI-THEFT ALARM) | C0488 |
| 3 | YPL10036 | 0.5D | WB | 22L (ANTI-THEFT ALARM) | C0488 |
| 5 | YPL10036 | 0.5H | SW | 22L (ANTI-THEFT ALARM) | C0266L |
| 7 | YPL10036 | 0.5D | YK | 767L (CENTRAL DOOR LOCKING) | C0459 |
| 9 | YPL10036 | 0.5D | OU | 22L (ANTI-THEFT ALARM) | C0007L |
| 10 | YPL10036 | 0.5D | WG | 768L (ALARM/CENTRAL DOOR LOCKING) | C0285 |
| 13 | AFU3752 | 0.5D | SCR | 22L (ANTI-THEFT ALARM) | C1582 |
| 14 | AFU3752 | 0.5D | LGS | 254L (ENGINE MANAGEMENT DIESEL) | C0872 |
| 16 | YPL10036 | 0.5D | PU | 22L (ANTI-THEFT ALARM) | S/JOINT SJ54 |
| 17 | YPL10036 | 0.5D | OLG | 22L (ANTI-THEFT ALARM) | C0040L |
| 20 | YPL10036 | 0.5D | BN | 22L (ANTI-THEFT ALARM) | C0488 |
| 25 | AFU3753 | 1.5D | PN | 768L (ALARM/CENTRAL DOOR LOCKING) | C0580L |
| 26 | AFU3752 | 0.5D | W | 22L (ANTI-THEFT ALARM) | C1136 |

### C0061R — ECU-Alarm

- **Location:** Behind RH side of Instrument panel — RHD condition illustrated
- **Housing part no.:** YPC110050 | **Colour:** GREY | **Cavities:** 26WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3752 | 0.5D | PW | 22R (ANTI-THEFT ALARM) | C0488 |
| 3 | YPL10036 | 0.5D | WB | 22R (ANTI-THEFT ALARM) | C0488 |
| 5 | YPL10036 | 0.5H | SW | 22R (ANTI-THEFT ALARM) | C2007 |
| 7 | YPL10036 | 0.5D | YK | 767R (CENTRAL DOOR LOCKING) | C0460 |
| 9 | YPL10036 | 0.5D | OU | 22R (ANTI-THEFT ALARM) | C0007R |
| 10 | YPL10036 | 0.5D | WG | 768R (ALARM/CENTRAL DOOR LOCKING) | C0285 |
| 13 | AFU3752 | 0.5D | SCR | 22R (ANTI-THEFT ALARM) | C1582 |
| 14 | AFU3752 | 0.5D | LGS | 254R (ENGINE MANAGEMENT DIESEL) | C0872 |
| 16 | YPL10036 | 0.5D | PU | 22R (ANTI-THEFT ALARM) | S/JOINT SJ54 |
| 17 | YPL10036 | 0.5D | OLG | 22R (ANTI-THEFT ALARM) | C0040R |
| 20 | YPL10036 | 0.5D | BN | 22R (ANTI-THEFT ALARM) | C0488 |
| 25 | AFU3753 | 1.5D | PN | 768R (ALARM/CENTRAL DOOR LOCKING) | C0580R |
| 26 | AFU3752 | 0.5D | W | 22R (ANTI-THEFT ALARM) | C1136 |

### C0064 — Switch-Fog guard-lamp-Rear

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC10523 | **Colour:** BLACK | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3752 | 0.5D | BS | 139L (LHD VEHICLES) | C0543 |
| 2 | AFU3752 | 0.5D | RO | 139L (LHD VEHICLES) | C0286 |
| 4 | AFU3752 | 0.5D | B | 139L (LHD VEHICLES) | C0289 |
| 5 | AFU3752 | 0.5D | RY | 139L (LHD VEHICLES) | S/JOINT SJ47 |

### C0068L — Resistor-Blower-motor

- **Location:** Rear RH side of engine compartment
- **Housing part no.:** YPC10181 | **Colour:** LIGHT GREY | **Cavities:** 3WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | DBP8548 | 1.0D | U | 14L (AIRCON) | S/JOINT SJ26 |
| 1 | DBP8548 | 1.0D | U | 153L (NO AIRCONDITIONING) | C0058 |
| 2 | YPL10027 | 1.5D | BN | 139L (LHD VEHICLES) | C0058 |
| 3 | YPL10027 | 1.5D | NR | 139L (LHD VEHICLES) | S/JOINT SJ24 |

### C0068R — Resistor pack

- **Location:** Rear LH side of engine compartment
- **Housing part no.:** YPC10181 | **Colour:** LIGHT GREY | **Cavities:** 3WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | DBP8548 | 1.0D | U | 14R (AIRCON) | S/JOINT SJ27 |
| 1 | DBP8548 | 1.0D | U | 153R (NO AIRCONDITIONING) | C0058 |
| 2 | YPL10027 | 1.5D | BN | 200R (RHD VEHICLES) | C0058 |
| 3 | YPL10027 | 1.5D | NR | 200R (RHD VEHICLES) | S/JOINT SJ25 |

### C0070 — Motor-Headlamp-levelling-RH

- **Location:** Behind RH headlamp
- **Housing part no.:** YPC10426 | **Colour:** NATURAL | **Cavities:** 3WY
- **Harness:** WING RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10073 | 0.5D | UY | 107 (HEADLAMP LEVEL (MANUAL)) | C1267 |
| 2 | YPL10073 | 0.5D | B | 107 (HEADLAMP LEVEL (MANUAL)) | CTAP |
| 3 | YPL10073 | 0.5D | RO | 107 (HEADLAMP LEVEL (MANUAL)) | C1267 |

### C0071 — Motor-Headlamp-levelling-LH

- **Location:** Behind LH headlamp
- **Housing part no.:** YPC10426 | **Colour:** NATURAL | **Cavities:** 3WY
- **Harness:** WING LH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10073 | 0.5D | UY | 107 (HEADLAMP LEVEL (MANUAL)) | C1265 |
| 2 | YPL10073 | 0.5D | B | 107 (HEADLAMP LEVEL (MANUAL)) | CTAP |
| 3 | YPL10073 | 0.5D | RO | 107 (HEADLAMP LEVEL (MANUAL)) | C1265 |

### C0072 — Switch-Heated-rear screen

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC10525 | **Colour:** BLUE | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3752 | 0.5D | WG | 499 (LEGACY ALL CCT) | C0285 |
| 2 | AFU3752 | 0.5D | RO | 499 (LEGACY ALL CCT) | S/JOINT SJ68 |
| 4 | AFU3752 | 0.5D | WB | 499 (LEGACY ALL CCT) | C0285 |
| 5 | AFU3752 | 0.5D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ13 |

### C0073 — Switch-Washer-Rear screen

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC10525 | **Colour:** BLUE | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3752 | 0.5D | WG | 499 (LEGACY ALL CCT) | S/JOINT SJ33 |
| 2 | AFU3752 | 0.5D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ13 |
| 4 | AFU3752 | 0.5D | BLG | 139L (LHD VEHICLES) | C1264L |
| 4 | AFU3752 | 0.5D | BLG | 200R (RHD VEHICLES) | C1264R |
| 5 | AFU3752 | 0.5D | RO | 499 (LEGACY ALL CCT) | S/JOINT SJ68 |

### C0074 — Cigar lighter-Front

- **Location:** Instrument panel-Center
- **Housing part no.:** AFU4521 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU4522 | 0.5D | RO | 499 (LEGACY ALL CCT) | S/JOINT SJ67 |

### C0075L — Switch-Brake pedal

- **Location:** Driver footwell
- **Housing part no.:** YPC801290 | **Colour:** LIGHT GREY | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500450 | 1.5D | GO | 139L (LHD VEHICLES) | C0580L |
| 2 | YPL500450 | 1.5D | GP | 139L (LHD VEHICLES) | C0288 |

### C0075R — Switch-Brake pedal

- **Location:** Driver footwell
- **Housing part no.:** YPC801290 | **Colour:** LIGHT GREY | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500450 | 1.5D | GO | 200R (RHD VEHICLES) | C0580R |
| 2 | YPL500450 | 1.5D | GP | 200R (RHD VEHICLES) | C0288 |

### C0079 — Switch-Wiper-Rear

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC10524 | **Colour:** WHITE | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3752 | 0.5D | BG | 499 (LEGACY ALL CCT) | C0376 |
| 2 | AFU3752 | 0.5D | RO | 499 (LEGACY ALL CCT) | S/JOINT SJ68 |
| 4 | AFU3752 | 0.5D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ13 |

### C0089 — Cigar lighter-Front

- **Location:** Instrument panel-Center
- **Housing part no.:** AFU3199 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL902180 | 1.0D | B | 499 (LEGACY ALL CCT) | C0289 |
| 2 | YPL902180 | 1.0D | PG | 200R (RHD VEHICLES) | C0582R |
| 2 | YPL902180 | 1.0D | PG | 139L (LHD VEHICLES) | C0582L |

### C0090L — Switch-Ignition

- **Location:** Behind steering column cowl
- **Housing part no.:** YPC10245 | **Colour:** RED | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ADU9568 | 4.0D | WR | 139L (LHD VEHICLES) | C3768 |

### C0090R — Switch-Ignition

- **Location:** Behind steering column cowl
- **Housing part no.:** YPC10245 | **Colour:** RED | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ADU9568 | 4.0D | WR | 200R (RHD VEHICLES) | C3768 |

### C0091 — Switch-Handbrake

- **Location:** Base of handbrake lever
- **Housing part no.:** ADU8339 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5D | WY | 499 (LEGACY ALL CCT) | C0288 |

### C0092 — Radio-CD player

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC10191 | **Colour:** BROWN | **Cavities:** 8WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ALU1033 | 0.5D | BG | 192 (REAR SPEAKERS) | C0376 |
| 2 | ALU1033 | 0.5D | BU | 192 (REAR SPEAKERS) | C0376 |
| 3 | ALU1033 | 0.5D | BK | 769 (RADIO) | C1577 |
| 4 | ALU1033 | 0.5D | BR | 769 (RADIO) | C0369 |
| 5 | ALU1033 | 0.5D | BW | 769 (RADIO) | C0340 |
| 6 | ALU1033 | 0.5D | BN | 769 (RADIO) | C1492 |
| 7 | ALU1033 | 0.5D | BY | 192 (REAR SPEAKERS) | C0376 |
| 8 | ALU1033 | 0.5D | BO | 192 (REAR SPEAKERS) | C0376 |

### C0093 — Switch-Headlamp-levelling

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC10004 | **Colour:** NATURAL | **Cavities:** 6WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 2 | AFU3567 | 1.0D | UY | 107 (HEADLAMP LEVEL (MANUAL)) | S/JOINT SJ56 |
| 3 | AFU3726 | 0.5D | B | 107 (HEADLAMP LEVEL (MANUAL)) | C0289 |
| 4 | AFU3726 | 0.5D | RO | 107 (HEADLAMP LEVEL (MANUAL)) | C0286 |
| 5 | AFU3726 | 0.5D | RO | 107 (HEADLAMP LEVEL (MANUAL)) | C0286 |

### C0094L — Switch-Ignition

- **Location:** Behind steering column cowl
- **Housing part no.:** ADU8339 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ADU9568 | 4.0D | W | 139L (LHD VEHICLES) | S/JOINT SJ3 |

### C0094R — Switch-Ignition

- **Location:** Behind steering column cowl
- **Housing part no.:** ADU8339 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ADU9568 | 4.0D | W | 200R (RHD VEHICLES) | S/JOINT SJ4 |

### C0096 — Switch-Hazard-warning

- **Location:** Instrument panel-Center
- **Housing part no.:** AFU3731 | **Colour:** NATURAL | **Cavities:** 10WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3560 | 1.0D | WG | 139L (LHD VEHICLES) | C0580L |
| 1 | AFU3560 | 1.0D | WG | 200R (RHD VEHICLES) | C0580R |
| 2 | AFU3560 | 1.0D | PN | 139L (LHD VEHICLES) | S/JOINT SJ77A |
| 2 | AFU3560 | 1.0D | PN | 200R (RHD VEHICLES) | S/JOINT SJ126 |
| 3 | YPL10002 | 1.5D | LG | 139L (LHD VEHICLES) | C0536L |
| 3 | YPL10002 | 1.5D | LG | 200R (RHD VEHICLES) | C0536R |
| 4 | AFU3572 | 0.5D | RO | 499 (LEGACY ALL CCT) | S/JOINT SJ68 |
| 5 | AFU3572 | 0.5D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ13 |
| 6 | YPL10002 | 1.5D | LGN | 139L (LHD VEHICLES) | S/JOINT SJ79 |
| 6 | YPL10002 | 1.5D | LGN | 200R (RHD VEHICLES) | S/JOINT SJ44 |
| 7 | AFU3560 | 1.0D | GR | 499 (LEGACY ALL CCT) | C0287 |
| 8 | AFU3572 | 0.5D | BR | 200R (RHD VEHICLES) | C1040R |
| 8 | AFU3572 | 0.5D | BR | 139L (LHD VEHICLES) | C1040L |
| 9 | AFU3560 | 1.0D | GW | 499 (LEGACY ALL CCT) | C0287 |

### C0098 — Radio-CD player

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC10190 | **Colour:** GREY | **Cavities:** 8WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 4 | ALU1033 | 0.5D | PN | 769 (RADIO) | S/JOINT SJ58 |
| 6 | ALU1033 | 0.5D | RO | 499 (LEGACY ALL CCT) | S/JOINT SJ68 |
| 7 | ALU1033 | 0.5D | WO | 769L (RADIO) | C0582L |
| 7 | ALU1033 | 0.5D | WO | 769R (RADIO) | C0582R |
| 8 | AFU3415 | 1.0D | B | 499 (LEGACY ALL CCT) | C0361 |

### C0099L — Switch-Ignition

- **Location:** Behind steering column cowl
- **Housing part no.:** YPC115690 | **Colour:** GREEN | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ADU9568 | 4.0D | WO | 139L (LHD VEHICLES) | C0582L |

### C0099R — Switch-Ignition

- **Location:** Behind steering column cowl
- **Housing part no.:** YPC115690 | **Colour:** GREEN | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ADU9568 | 4.0D | WO | 200R (RHD VEHICLES) | C0582R |

### C0100 — Switch-Buckle-Driver

- **Location:** Beneath center of vehicle
- **Housing part no.:** AFU3584 | **Colour:** NATURAL | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | DBP8550 | 0.5D | WP | 139L (LHD VEHICLES) | C1040L |
| 2 | DBP8550 | 0.5D | B | 139L (LHD VEHICLES) | C0289 |

### C0104 — Switch-Door-Rear-LH

- **Location:** In LH 'B' post
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** C/POST ASSY REAR SIDE DOORS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.75D | PU | 499 (LEGACY ALL CCT) | S/JOINT SJ1 |

### C0108 — Switch-Door-Rear-RH

- **Location:** In RH 'B' post
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** C/POST ASSY REAR SIDE DOORS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.75D | PU | 499 (LEGACY ALL CCT) | S/JOINT SJ1 |

### C0114 — Unit-Fuel Tank

- **Location:** Above fuel tank
- **Housing part no.:** YPC803510 | **Colour:** BLACK | **Cavities:** 6WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPE100740 | 0.75D | GO | 770 (90 PUMA ENGINE) | C0390 |
| 2 | YPE100740 | 0.75D | YP | 770 (90 PUMA ENGINE) | C0390 |
| 3 | YPL901440 | 2.5D | B | 770 (90 PUMA ENGINE) | C1964 |
| 4 | YPL901440 | 2.5D | NS | 770 (90 PUMA ENGINE) | C0390 |

### C0115 — Unit-Fuel Tank

- **Location:** Above fuel tank
- **Housing part no.:** YPC803510 | **Colour:** BLACK | **Cavities:** 6WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPE100740 | 0.75D | GO | 772 (130 PUMA ENGINE) | C1763 |
| 1 | YPE100740 | 0.75D | GO | 771 (110 PUMA ENGINE) | C1759 |
| 1 | YPE100740 | 0.75D | GO | 985 (110 PUMA ENGINE HCPU) | C1759 |
| 2 | YPE100740 | 0.75D | YP | 772 (130 PUMA ENGINE) | C1763 |
| 2 | YPE100740 | 0.75D | YP | 771 (110 PUMA ENGINE) | C1759 |
| 2 | YPE100740 | 0.75D | YP | 985 (110 PUMA ENGINE HCPU) | C1759 |
| 3 | YPL901440 | 2.5D | B | 771 (110 PUMA ENGINE) | C1967 |
| 3 | YPL901440 | 2.5D | B | 772 (130 PUMA ENGINE) | C1968 |
| 3 | YPL901440 | 2.5D | B | 985 (110 PUMA ENGINE HCPU) | C1967 |
| 4 | YPL901440 | 2.5D | NS | 771 (110 PUMA ENGINE) | C1759 |
| 4 | YPL901440 | 2.5D | NS | 772 (130 PUMA ENGINE) | C1763 |
| 4 | YPL901440 | 2.5D | NS | 985 (110 PUMA ENGINE HCPU) | C1759 |

### C0121 — Tail lamp unit-LH

- **Location:** LH rear of vehicle
- **Housing part no.:** YPC10068 | **Colour:** BLACK | **Cavities:** 3WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 1.5D | B | 770 (90 PUMA ENGINE) | S/JOINT SJ27 |
| 1 | AFU3802 | 1.5D | B | 771 (110 PUMA ENGINE) | S/JOINT SJ28 |
| 2 | AFU3802 | 1.5D | GP | 771 (110 PUMA ENGINE) | S/JOINT SJ20 |
| 2 | AFU3802 | 1.5D | GP | 770 (90 PUMA ENGINE) | S/JOINT SJ14 |
| 3 | AFU3802 | 1.5D | RB | 771 (110 PUMA ENGINE) | S/JOINT SJ19 |
| 3 | AFU3802 | 1.5D | RB | 770 (90 PUMA ENGINE) | S/JOINT SJ13 |

### C0123 — Switch-Override-Inertia switch

- **Location:** Rear RH side of engine compartment
- **Housing part no.:** YPC10068 | **Colour:** BLACK | **Cavities:** 3WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10062 | 0.5D | RB | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ71 |
| 3 | YPL10062 | 0.5D | RG | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ70 |

### C0124 — Relay-Rear-wiper

- **Location:** Center of taildoor, behind trim panel
- **Housing part no.:** YPP10001 | **Colour:** BLACK | **Cavities:** 9WY
- **Harness:** TAILDOOR HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 2 | AFU3228 | 1.0D | RLG | 193 (WIPERS & WASHERS REAR) | C0388 |
| 4 | AFU3228 | 1.0D | BG | 193 (WIPERS & WASHERS REAR) | C1102 |
| 5 | AFU3228 | 1.0D | NLG | 193 (WIPERS & WASHERS REAR) | C1105 |
| 6 | AFU3228 | 1.0D | WG | 193 (WIPERS & WASHERS REAR) | S/JOINT SJ2 |
| 8 | AFU3228 | 1.0D | WG | 193 (WIPERS & WASHERS REAR) | S/JOINT SJ2 |

### C0125 — Tail lamp unit-RH

- **Location:** RH rear of vehicle
- **Housing part no.:** YPC10068 | **Colour:** BLACK | **Cavities:** 3WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 1.5D | B | 770 (90 PUMA ENGINE) | S/JOINT SJ2 |
| 1 | AFU3802 | 1.5D | B | 771 (110 PUMA ENGINE) | S/JOINT SJ3 |
| 2 | AFU3802 | 1.5D | GP | 770 (90 PUMA ENGINE) | S/JOINT SJ14 |
| 2 | AFU3802 | 1.5D | GP | 771 (110 PUMA ENGINE) | S/JOINT SJ20 |
| 3 | AFU3802 | 1.5D | RO | 771 (110 PUMA ENGINE) | S/JOINT SJ15 |
| 3 | AFU3802 | 1.5D | RO | 770 (90 PUMA ENGINE) | S/JOINT SJ9 |

### C0127 — Clutch-Compressor-Air-conditioning (A/C)

- **Location:** RH side of engine
- **Housing part no.:** YPC500750 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500410 | 1.0 | PW | AC | C0162 |
| 2 | YPL500410 | 1.0 | BG | LR | C0162 |

### C0131 — Switch-Heated-front screen

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC10524 | **Colour:** WHITE | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3752 | 0.5D | KO | 109R (HEATED FRONT SCREEN) | C1624R |
| 1 | AFU3752 | 0.5D | KO | 109L (HEATED FRONT SCREEN) | C1624L |
| 2 | AFU3752 | 0.5D | RO | 766 (COLD CLIMATE PACK) | S/JOINT SJ76 |
| 4 | AFU3752 | 0.5D | B | 766 (COLD CLIMATE PACK) | S/JOINT SJ20 |
| 5 | AFU3752 | 0.5D | PS | 766 (COLD CLIMATE PACK) | S/JOINT SJ42 |

### C0138 — License plate lamp

- **Location:** Base of 'D' post LH side
- **Housing part no.:** AFU3584 | **Colour:** NATURAL | **Cavities:** 2WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ10008 | 1.5D | RB | 771 (110 PUMA ENGINE) | S/JOINT SJ19 |
| 1 | YPJ10008 | 1.5D | RB | 770 (90 PUMA ENGINE) | S/JOINT SJ13 |
| 2 | YPJ10008 | 1.5D | B | 770 (90 PUMA ENGINE) | S/JOINT SJ27 |
| 2 | YPJ10008 | 1.5D | B | 771 (110 PUMA ENGINE) | S/JOINT SJ28 |

### C0139 — License plate lamp

- **Location:** Base of 'D' post LH side
- **Housing part no.:** YPQ10010 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPS10003 | 1.0D | B | 772 (130 PUMA ENGINE) | S/JOINT SJ1 |
| 1 | YPS10003 | 1.0D | B | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ1 |
| 2 | YPS10005 | 1.5D | B | 772 (130 PUMA ENGINE) | C2121 |
| 2 | YPS10005 | 1.5D | B | 985 (110 PUMA ENGINE HCPU) | C2121 |

### C0140 — License plate lamp

- **Location:** Base of 'D' post LH side
- **Housing part no.:** YPQ10008 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPS10005 | 1.5D | RB | 772 (130 PUMA ENGINE) | S/JOINT SJ23 |
| 1 | YPS10005 | 1.5D | RB | 985 (110 PUMA ENGINE HCPU) | C1305 |

### C0149 — Sensor-Mass air-flow (MAF)

- **Location:** RH side of engine compartment
- **Housing part no.:** YPH900370 | **Colour:** BLACK | **Cavities:** 6WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 2 | YPL802570 | 0.5 | PS | 254 (ENGINE MANAGEMENT DIESEL) | C0162 |
| 3 | YPL802570 | 0.5 | SP | 254 (ENGINE MANAGEMENT DIESEL) | C0162 |
| 4 | YPL802570 | 0.5 | U | 254 (ENGINE MANAGEMENT DIESEL) | C0162 |
| 5 | YPL802570 | 0.5 | YP | 254 (ENGINE MANAGEMENT DIESEL) | C0162 |

### C0162 — Engine harness to main harness

- **Location:** LH side of transfer box
- **Housing part no.:** YPC908090 | **Colour:** BLACK | **Cavities:** 12WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ000020 | 0.5 | YP | 254 (ENGINE MANAGEMENT DIESEL) | C0149 |
| 2 | YPJ000020 | 0.5 | GN | 254 (ENGINE MANAGEMENT DIESEL) | C0168 |
| 3 | YPJ900240 | 1.0 | BG | LR | C0127 |
| 4 | YPJ900040 | 2.5 | NG | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT S1BB17A |
| 5 | YPJ000020 | 0.5 | PS | 254 (ENGINE MANAGEMENT DIESEL) | C0149 |
| 6 | YPJ000020 | 0.5 | U | 254 (ENGINE MANAGEMENT DIESEL) | C0149 |
| 7 | YPJ000020 | 0.5 | SP | 254 (ENGINE MANAGEMENT DIESEL) | C0149 |
| 8 | YPJ000020 | 0.5 | SP | 254 (ENGINE MANAGEMENT DIESEL) | C0168 |
| 9 | YPJ900240 | 1.0 | PW | AC | C0127 |
| 10 | YPJ900240 | 0.75 | PN | 254 (ENGINE MANAGEMENT DIESEL) | C3356 |

### C0163 — Switch-Reverse-lamp

- **Location:** LH side of gearbox
- **Housing part no.:** YPC500750 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500410 | 1.0D | GN | 499 (LEGACY ALL CCT) | S/JOINT SJ49 |
| 2 | YPL500410 | 1.0D | LGP | 254 (ENGINE MANAGEMENT DIESEL) | C3766 |

### C0168 — Sensor-Crankshaft-position (CKP)

- **Location:** RH side of engine
- **Housing part no.:** AU5T-14A464-VCA | **Colour:**  | **Cavities:** 
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 0.5 | SP | 254 (ENGINE MANAGEMENT DIESEL) | C0162 |
| 2 | - | 0.5 | GN | 254 (ENGINE MANAGEMENT DIESEL) | C0162 |
| 3 | - | 0.5 | YP | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |

### C0175 — Sensor-Throttle-position (TP)

- **Location:** LH side of engine
- **Housing part no.:** YPC800150 | **Colour:** BLACK | **Cavities:** 6WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101890 | 0.75 | UO | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 2 | YPL101880 | 0.5 | YP | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 3 | YPL101880 | 0.5 | UW | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 4 | YPL101890 | 0.75 | Y | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 6 | YPL101880 | 0.5 | S | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |

### C0176 — Sensor-Camshaft-position (CMP)

- **Location:** LH side of engine
- **Housing part no.:** YPC903430 | **Colour:** GREY | **Cavities:** 3WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500570 | 0.75 | OG | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 2 | YPL500570 | 0.75 | OB | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 3 | YPL500560 | 0.5 | NU | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |

### C0178 — Starter motor

- **Location:** LH side of engine
- **Housing part no.:** YPG900850 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 25.0 | R | 254 (ENGINE MANAGEMENT DIESEL) | C0034 |

### C0179 — Starter motor

- **Location:** LH side of engine
- **Housing part no.:** YPG901690 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 4.0 | NG | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT S1BB17A |

### C0187 — Switch-Oil pressure

- **Location:** LH side of engine
- **Housing part no.:** YPC909180 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL801130 | 0.75 | S | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |

### C0189 — ECU-Glow plug

- **Location:** Rear LH side of engine compartment
- **Housing part no.:** YPC107890 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ASSEMBLY | 2.5 | UN | 254 (ENGINE MANAGEMENT DIESEL) | C2583 |
| 3 | ASSEMBLY | 2.5 | SP | 254 (ENGINE MANAGEMENT DIESEL) | C2583 |
| 4 | ASSEMBLY | 2.5 | PW | 254 (ENGINE MANAGEMENT DIESEL) | C2583 |
| 6 | ASSEMBLY | 2.5 | YU | 254 (ENGINE MANAGEMENT DIESEL) | C2583 |

### C0190 — ECU-Glow plug

- **Location:** Rear LH side of engine compartment
- **Housing part no.:** YPC804150 | **Colour:** GREY | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL801960 | 0.75D | G | 254 (ENGINE MANAGEMENT DIESEL) | C0872 |
| 2 | YPL801960 | 0.75D | NP | 254 (ENGINE MANAGEMENT DIESEL) | C0872 |
| 3 | YPL801960 | 0.75D | B | 254 (ENGINE MANAGEMENT DIESEL) | C1964 |
| 4 | YPL801970 | 0.35D | G | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ31 |
| 5 | YPL802040 | 6.0D | YR | 499 (LEGACY ALL CCT) | C3762 |

### C0192 — Battery

- **Location:** Beneath LH Front seat
- **Housing part no.:** YPG800580 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** BATTERY TO FUSEBOX HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 10.0D | N | 499 (LEGACY ALL CCT) | C0632 |

### C0195 — Speed transducer

- **Location:** Rear of transfer box
- **Housing part no.:** YPC10068 | **Colour:** BLACK | **Cavities:** 3WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10062 | 0.5D | WG | 254 (ENGINE MANAGEMENT DIESEL) | C3766 |
| 2 | YPL10062 | 0.5D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ11 |
| 3 | YPL10062 | 0.5D | BR | 139L (LHD VEHICLES) | C1040L |
| 3 | YPL10062 | 0.5D | BR | 200R (RHD VEHICLES) | C1040R |

### C0232 — Clock-Analogue

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC909280 | **Colour:** BLACK | **Cavities:** 6WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 2 | YPL101310 | 0.5D | RO | 499 (LEGACY ALL CCT) | S/JOINT SJ67 |
| 5 | YPL101310 | 0.5D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ13 |
| 6 | YPL101310 | 0.5D | PN | 499 (LEGACY ALL CCT) | S/JOINT SJ60 |

### C0237 — Heated seat-LH

- **Location:** Beneath front seat — RH side illustrated LH side similar
- **Housing part no.:** YPC111740 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** SEAT LINK HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101910 | 0.75D | US | 56 (STARTING & CHARGING K1.8) | C0751 |
| 2 | YPL101910 | 0.75D | B | 56 (STARTING & CHARGING K1.8) | C0751 |

### C0242 — Switch-Window-Front-RH

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC113220 | **Colour:** WHITE | **Cavities:** 6WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3753 | 1.5D | B | 248 (WINDOW LIFT FRONT) | C0289 |
| 2 | AFU3753 | 1.5D | SO | 247L (WINDOW LIFT) | C0582L |
| 2 | AFU3753 | 1.5D | SO | 247R (WINDOW LIFT) | C0582R |
| 3 | AFU3753 | 1.5D | OU | 247R (WINDOW LIFT) | C0464 |
| 3 | AFU3753 | 1.5D | OU | 247L (WINDOW LIFT) | C0464 |
| 4 | AFU3753 | 1.5D | OR | 247R (WINDOW LIFT) | C0464 |
| 4 | AFU3753 | 1.5D | OR | 247L (WINDOW LIFT) | C0464 |
| 6 | AFU3752 | 0.5D | RO | 248 (WINDOW LIFT FRONT) | C0286 |

### C0247 — Heated windshield

- **Location:** Instrument panel-left-upper
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ADU9568 | 2.5D | PS | 766 (COLD CLIMATE PACK) | S/JOINT SJ42 |

### C0249 — Switch-Heater-Seat-RH

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC10523 | **Colour:** BLACK | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3753 | 1.0D | LGW | 766L (COLD CLIMATE PACK) | C0582L |
| 1 | AFU3753 | 1.0D | LGW | 766R (COLD CLIMATE PACK) | C0582R |
| 2 | AFU3752 | 0.5D | RO | 766 (COLD CLIMATE PACK) | S/JOINT SJ76 |
| 4 | AFU3753 | 0.75D | UK | 766 (COLD CLIMATE PACK) | C1403 |
| 5 | AFU3752 | 0.5D | B | 766 (COLD CLIMATE PACK) | S/JOINT SJ20 |

### C0250 — Switch-Heater-Seat-LH

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC10523 | **Colour:** BLACK | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3753 | 1.0D | LGW | 766R (COLD CLIMATE PACK) | C0582R |
| 1 | AFU3753 | 1.0D | LGW | 766L (COLD CLIMATE PACK) | C0582L |
| 2 | AFU3752 | 0.5D | RO | 766 (COLD CLIMATE PACK) | S/JOINT SJ76 |
| 4 | AFU3753 | 0.75D | US | 766 (COLD CLIMATE PACK) | C1401 |
| 5 | AFU3752 | 0.5D | B | 766 (COLD CLIMATE PACK) | S/JOINT SJ20 |

### C0259 — Roof harness to main harness

- **Location:** Headlining - Front RH side
- **Housing part no.:** YPC10544 | **Colour:** LIGHT GREY | **Cavities:** 10WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ10002 | 0.5D | B | 902 (90 CWS) | C1991 |
| 1 | YPJ10002 | 0.5D | B | 903 (110 CWS) | C1209 |
| 1 | YPJ10002 | 0.5D | B | 904 (INTERIOR LAMPS FRONT) | C1210 |
| 2 | YPJ10001 | 1.0D | PW | 902 (90 CWS) | C0357 |
| 2 | YPJ10001 | 1.0D | PW | 903 (110 CWS) | C0356 |
| 2 | YPJ10001 | 1.0D | PW | 904 (INTERIOR LAMPS FRONT) | C0355 |
| 3 | YPJ10001 | 1.0D | PN | 902 (90 CWS) | C0357 |
| 3 | YPJ10001 | 1.0D | PN | 903 (110 CWS) | C0356 |
| 3 | YPJ10001 | 1.0D | PN | 904 (INTERIOR LAMPS FRONT) | C0355 |
| 4 | YPJ10002 | 0.5D | PU | 902 (90 CWS) | C0615 |
| 4 | YPJ10002 | 0.5D | PU | 903 (110 CWS) | C1992 |
| 4 | YPJ10002 | 0.5D | PU | 909 (CDL 90 HARDTOP SWITCH) | C1993 |
| 4 | YPJ10002 | 0.5D | PU | 910 (CDL 110 HARDTOP SWITCH) | C1994 |
| 5 | YPJ10006 | 1.5D | K | 905 (CDL 90 ST WAGON) | C1986 |
| 5 | YPJ10006 | 1.5D | K | 906 (CDL 110 ST WAGON) | C1987 |
| 5 | YPJ10006 | 1.5D | K | 907 (CDL 90 HARDTOP) | C1984 |
| 5 | YPJ10006 | 1.5D | K | 908 (CDL 110 HARDTOP) | C0617 |
| 6 | YPJ10006 | 1.5D | O | 905 (CDL 90 ST WAGON) | C1986 |
| 6 | YPJ10006 | 1.5D | O | 906 (CDL 110 ST WAGON) | C1987 |
| 6 | YPJ10006 | 1.5D | O | 907 (CDL 90 HARDTOP) | C1984 |
| 6 | YPJ10006 | 1.5D | O | 908 (CDL 110 HARDTOP) | C0617 |
| 8 | YPJ10002 | 0.5D | BN | 901 (ULTRASONIC CANTRAIL) | C0359 |
| 8 | YPJ10002 | 0.5D | BN | 900 (ULTRASONIC0 TRUCK-CB) | C0719 |
| 9 | YPJ10002 | 0.5D | B | 901 (ULTRASONIC CANTRAIL) | C0359 |
| 9 | YPJ10002 | 0.5D | B | 900 (ULTRASONIC0 TRUCK-CB) | C0719 |
| 10 | YPJ10002 | 0.5D | WB | 901 (ULTRASONIC CANTRAIL) | C0359 |
| 10 | YPJ10002 | 0.5D | WB | 900 (ULTRASONIC0 TRUCK-CB) | C0719 |

### C0266L — Switch-Door-LH

- **Location:** LH 'A' post
- **Housing part no.:** ADU8339 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5H | SW | 22L (ANTI-THEFT ALARM) | C0061L |

### C0266R — Switch-Door-LH

- **Location:** LH 'A' post
- **Housing part no.:** ADU8339 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5H | PU | 22R (ANTI-THEFT ALARM) | S/JOINT SJ54 |

### C0272 — Throttle-EGR-Inlet

- **Location:** LH side of engine
- **Housing part no.:** YPC911180 | **Colour:** GREY | **Cavities:** 6WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL905100 | 0.75 | WP | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 2 | YPL905100 | 0.5 | SW | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 4 | YPL905100 | 0.5 | GP | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 5 | YPL905100 | 0.75 | YU | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 6 | YPL905100 | 0.5 | SU | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |

### C0275 — Switch pack-Air-conditioning (A/C)

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC10526 | **Colour:** GREEN | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3753 | 1.0D | WG | 14L (AIRCON) | C0580L |
| 1 | AFU3753 | 1.0D | WG | 14R (AIRCON) | C0580R |
| 2 | AFU3752 | 0.5D | RO | 14 (AIRCON) | C0286 |
| 4 | AFU3753 | 1.0D | BS | 14 (AIRCON) | S/JOINT SJ21 |
| 5 | AFU3753 | 1.0D | B | 14 (AIRCON) | S/JOINT SJ14 |

### C0278 — Switch-Wash/wipe-Windscreen

- **Location:** Underside of steering column
- **Housing part no.:** YPC10038 | **Colour:** NATURAL | **Cavities:** 6WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10002 | 2.0D | ULG | 200R (RHD VEHICLES) | C0030 |
| 2 | YPL10002 | 1.5D | LGB | 200R (RHD VEHICLES) | C0285 |
| 3 | YPL10002 | 1.5D | WG | 200R (RHD VEHICLES) | C0303R |
| 4 | YPL10002 | 2.0D | YLG | 200R (RHD VEHICLES) | C0303R |
| 5 | YPL10002 | 2.0D | RLG | 200R (RHD VEHICLES) | C0030 |
| 6 | YPL10002 | 2.0D | WG | 200R (RHD VEHICLES) | S/JOINT SJ32 |

### C0280A — Fan-Condenser

- **Location:** In front of the radiator
- **Housing part no.:** YPC110300 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPE100330 | 2.5D | BG | 14 (AIRCON) | C3764 |
| 2 | YPE100330 | 2.0D | B | 14 (AIRCON) | C0550 |

### C0282L — Relay-Headlamp

- **Location:** Behind LH side of Instrument panel — LHD condition illustrated
- **Housing part no.:** AFU3271 | **Colour:** YELLOW | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 30 | YPL10045 | 2.5D | UR | 139L (LHD VEHICLES) | C3764 |
| 85 | AFU3119 | 0.5D | B | 139L (LHD VEHICLES) | C0289 |
| 86 | AFU3119 | 0.5D | WG | 139L (LHD VEHICLES) | C0285 |
| 87 | AFU3120 | 2.0D | U | 139L (LHD VEHICLES) | S/JOINT SJ38 |

### C0282R — Relay-Headlamp

- **Location:** Behind RH side of Instrument panel — RHD condition illustrated
- **Housing part no.:** AFU3271 | **Colour:** YELLOW | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 30 | YPL10045 | 2.5D | UR | 200R (RHD VEHICLES) | C3764 |
| 85 | AFU3119 | 0.5D | B | 200R (RHD VEHICLES) | C0289 |
| 86 | AFU3119 | 0.5D | WG | 200R (RHD VEHICLES) | C0285 |
| 87 | YPL10045 | 2.5D | U | 200R (RHD VEHICLES) | S/JOINT SJ61 |

### C0285 — Header

- **Location:** Behind center of Instrument panel
- **Housing part no.:** YQC10004 | **Colour:** YELLOW | **Cavities:** 20WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3572 | 0.5D | WG | 200R (RHD VEHICLES) | C1040R |
| 1 | AFU3572 | 0.5D | WG | 139L (LHD VEHICLES) | C1040L |
| 2 | AFU3572 | 0.5D | WG | 499 (LEGACY ALL CCT) | C0072 |
| 3 | AFU3572 | 0.5D | WG | 139L (LHD VEHICLES) | C0580L |
| 3 | AFU3572 | 0.5D | WG | 200R (RHD VEHICLES) | C0580R |
| 4 | AFU3572 | 0.5D | WG | 499 (LEGACY ALL CCT) | C0285 |
| 5 | AFU3572 | 0.5D | WG | 499 (LEGACY ALL CCT) | C0285 |
| 6 | AFU3572 | 0.5D | WG | 247L (WINDOW LIFT) | C3416L |
| 6 | AFU3572 | 0.5D | WG | 247R (WINDOW LIFT) | C3416R |
| 6 | AFU3572 | 0.5D | WG | 95L (WIPERS & WASHERS) | C3416L |
| 6 | AFU3572 | 0.5D | WG | 95R (WIPERS & WASHERS) | C3416R |
| 7 | AFU3572 | 0.5D | WG | 766R (COLD CLIMATE PACK) | C1624R |
| 7 | AFU3572 | 0.5D | WG | 766L (COLD CLIMATE PACK) | C1624L |
| 8 | AFU3572 | 0.5D | WG | 139L (LHD VEHICLES) | C0282L |
| 8 | AFU3572 | 0.5D | WG | 200R (RHD VEHICLES) | C0282R |
| 9 | AFU3572 | 0.5D | WG | 768R (ALARM/CENTRAL DOOR LOCKING) | C0061R |
| 9 | AFU3572 | 0.5D | WG | 768L (ALARM/CENTRAL DOOR LOCKING) | C0061L |
| 10 | AFU3572 | 0.5D | WG | 22L (ANTI-THEFT ALARM) | C0580L |
| 10 | AFU3572 | 0.5D | WG | 22R (ANTI-THEFT ALARM) | C0580R |
| 11 | AFU3572 | 0.5D | B | 22L (ANTI-THEFT ALARM) | C1264L |
| 11 | AFU3572 | 0.5D | B | 22R (ANTI-THEFT ALARM) | C1264R |
| 13 | AFU3572 | 0.5D | WB | 200R (RHD VEHICLES) | C1040R |
| 13 | AFU3572 | 0.5D | WB | 139L (LHD VEHICLES) | C1040L |
| 14 | AFU3572 | 0.5D | WB | 499 (LEGACY ALL CCT) | C3766 |
| 15 | AFU3572 | 0.5D | WB | 499 (LEGACY ALL CCT) | C0072 |
| 17 | YPL10002 | 1.5D | LGB | 139L (LHD VEHICLES) | C1264L |
| 17 | YPL10002 | 1.5D | LGB | 200R (RHD VEHICLES) | C1264R |
| 18 | YPL10002 | 1.5D | LGB | 200R (RHD VEHICLES) | C0278 |
| 18 | YPL10002 | 1.5D | LGB | 139L (LHD VEHICLES) | C1740 |
| 19 | YPL10002 | 1.5D | LGB | 139L (LHD VEHICLES) | C0303L |
| 19 | YPL10002 | 1.5D | LGB | 200R (RHD VEHICLES) | C0303R |

### C0286 — Header

- **Location:** Behind center of Instrument panel
- **Housing part no.:** YQC10002 | **Colour:** GREY | **Cavities:** 20WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3560 | 1.0D | RO | 200R (RHD VEHICLES) | C0581R |
| 1 | AFU3560 | 1.0D | RO | 139L (LHD VEHICLES) | C0581L |
| 2 | AFU3572 | 0.5D | RO | 248 (WINDOW LIFT FRONT) | C0242 |
| 3 | AFU3572 | 0.5D | RO | 248 (WINDOW LIFT FRONT) | C0321 |
| 4 | AFU3572 | 0.5D | RO | 499 (LEGACY ALL CCT) | S/JOINT SJ67 |
| 5 | AFU3572 | 0.5D | RO | 107 (HEADLAMP LEVEL (MANUAL)) | C0093 |
| 6 | AFU3572 | 0.5D | RO | 107 (HEADLAMP LEVEL (MANUAL)) | C0093 |
| 7 | AFU3560 | 1.0D | RO | 107L (HEADLAMP LEVEL (MANUAL)) | C1264L |
| 7 | AFU3560 | 1.0D | RO | 107R (HEADLAMP LEVEL (MANUAL)) | C1264R |
| 8 | AFU3572 | 0.5D | RO | 499 (LEGACY ALL CCT) | C0286 |
| 9 | AFU3572 | 0.5D | OW | 22R (ANTI-THEFT ALARM) | C0057R |
| 9 | AFU3572 | 0.5D | OW | 22L (ANTI-THEFT ALARM) | C0057L |
| 10 | AFU3572 | 0.5D | OW | 22R (ANTI-THEFT ALARM) | C0731R |
| 10 | AFU3572 | 0.5D | OW | 22L (ANTI-THEFT ALARM) | C0731L |
| 11 | AFU3572 | 0.5D | B | 22L (ANTI-THEFT ALARM) | C1264L |
| 11 | AFU3572 | 0.5D | B | 22R (ANTI-THEFT ALARM) | C1264R |
| 13 | AFU3572 | 0.5D | RO | 499 (LEGACY ALL CCT) | C0286 |
| 14 | AFU3560 | 1.0D | RO | 107 (HEADLAMP LEVEL (MANUAL)) | C1266 |
| 15 | AFU3572 | 0.5D | RO | 139L (LHD VEHICLES) | C0064 |
| 15 | AFU3572 | 0.5D | RO | 200R (RHD VEHICLES) | C1741 |
| 16 | AFU3572 | 0.5D | RO | 499 (LEGACY ALL CCT) | S/JOINT SJ68 |
| 17 | AFU3572 | 0.5D | RO | 766 (COLD CLIMATE PACK) | S/JOINT SJ76 |
| 18 | AFU3572 | 0.5D | RO | 14 (AIRCON) | C0275 |

### C0287 — Header

- **Location:** Behind center of Instrument panel
- **Housing part no.:** YQC10005 | **Colour:** BLUE | **Cavities:** 20WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3560 | 1.0D | GR | 499 (LEGACY ALL CCT) | C0376 |
| 2 | AFU3560 | 1.0D | GR | 499 (LEGACY ALL CCT) | C0096 |
| 3 | AFU3572 | 0.5D | GR | 200R (RHD VEHICLES) | C1040R |
| 3 | AFU3572 | 0.5D | GR | 139L (LHD VEHICLES) | C1040L |
| 4 | AFU3572 | 0.5D | GR | 200R (RHD VEHICLES) | C1042 |
| 4 | AFU3572 | 0.5D | GR | 139L (LHD VEHICLES) | C1739 |
| 5 | AFU3572 | 0.5D | GR | 22R (ANTI-THEFT ALARM) | C0057R |
| 5 | AFU3572 | 0.5D | GR | 22L (ANTI-THEFT ALARM) | C0057L |
| 6 | AFU3572 | 0.5D | GR | 139L (LHD VEHICLES) | C1264L |
| 6 | AFU3572 | 0.5D | GR | 200R (RHD VEHICLES) | C1264R |
| 7 | YPL10002 | 1.5D | PB | 200R (RHD VEHICLES) | C1042 |
| 7 | YPL10002 | 1.5D | PB | 139L (LHD VEHICLES) | C1739 |
| 8 | YPL10002 | 1.5D | PS | 22R (ANTI-THEFT ALARM) | C0581R |
| 8 | YPL10002 | 1.5D | PB | 22L (ANTI-THEFT ALARM) | C0581L |
| 9 | AFU3560 | 0.75D | PB | 139L (LHD VEHICLES) | C1264L |
| 9 | AFU3560 | 0.75D | PB | 200R (RHD VEHICLES) | C1264R |
| 10 | AFU3560 | 0.75D | PB | 499 (LEGACY ALL CCT) | C1266 |
| 11 | AFU3572 | 0.5D | PN | 499 (LEGACY ALL CCT) | S/JOINT SJ60 |
| 12 | AFU3572 | 0.5D | PN | 200R (RHD VEHICLES) | C1040R |
| 12 | AFU3572 | 0.5D | PN | 139L (LHD VEHICLES) | C1040L |
| 13 | AFU3572 | 0.5D | PN | 22L (ANTI-THEFT ALARM) | C0040L |
| 13 | AFU3572 | 0.5D | PN | 22R (ANTI-THEFT ALARM) | C0040R |
| 14 | AFU3572 | 0.5D | PN | 769 (RADIO) | S/JOINT SJ58 |
| 15 | AFU3560 | 1.0D | GW | 499 (LEGACY ALL CCT) | C0376 |
| 16 | AFU3560 | 1.0D | GW | 499 (LEGACY ALL CCT) | C0096 |
| 17 | AFU3572 | 0.5D | GW | 200R (RHD VEHICLES) | C1040R |
| 17 | AFU3572 | 0.5D | GW | 139L (LHD VEHICLES) | C1040L |
| 18 | AFU3572 | 0.5D | GW | 200R (RHD VEHICLES) | C1042 |
| 18 | AFU3572 | 0.5D | GW | 139L (LHD VEHICLES) | C1739 |
| 19 | AFU3572 | 0.5D | GW | 22R (ANTI-THEFT ALARM) | C0057R |
| 19 | AFU3572 | 0.5D | GW | 139L (LHD VEHICLES) | C0057L |
| 20 | AFU3572 | 0.5D | GW | 499 (LEGACY ALL CCT) | C1266 |

### C0288 — Header

- **Location:** Behind center of Instrument panel
- **Housing part no.:** YQC10003 | **Colour:** ORANGE | **Cavities:** 20WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3572 | 0.5D | RB | 139L (LHD VEHICLES) | C1264L |
| 1 | AFU3572 | 0.5D | RB | 200R (RHD VEHICLES) | C1264R |
| 2 | AFU3572 | 0.5D | RB | 200R (RHD VEHICLES) | C1040R |
| 2 | AFU3572 | 0.5D | RB | 139L (LHD VEHICLES) | C1040L |
| 3 | AFU3560 | 0.75D | RB | 499 (LEGACY ALL CCT) | C0376 |
| 4 | AFU3560 | 1.0D | RB | 139L (LHD VEHICLES) | C0581L |
| 4 | AFU3560 | 1.0D | RB | 200R (RHD VEHICLES) | C0581R |
| 5 | YPL10002 | 1.5D | GP | 200R (RHD VEHICLES) | C0075R |
| 5 | YPL10002 | 1.5D | GP | 139L (LHD VEHICLES) | C0075L |
| 6 | YPL10002 | 1.5D | GP | 1 (ABS) | S/JOINT SJ51 |
| 6 | YPL10002 | 1.5D | GP | 151 (NO ABS) | C0376 |
| 7 | AFU3560 | 0.75D | GP | 499 (LEGACY ALL CCT) | C0872 |
| 8 | YPL10002 | 1.5D | U | 22 (ANTI-THEFT ALARM) | S/JOINT SJ36 |
| 10 | YPL10002 | 1.5D | PN | 22L (ANTI-THEFT ALARM) | S/JOINT SJ40 |
| 10 | YPL10002 | 1.5D | PN | 22R (ANTI-THEFT ALARM) | S/JOINT SJ65 |
| 11 | YPL10002 | 1.5D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ11 |
| 12 | AFU3572 | 0.5D | B | 200R (RHD VEHICLES) | C1040R |
| 12 | AFU3572 | 0.5D | B | 139L (LHD VEHICLES) | C1040L |
| 13 | YPL10002 | 1.5D | B | 499 (LEGACY ALL CCT) | C0288 |
| 14 | YPL10002 | 1.5D | B | 499 (LEGACY ALL CCT) | C0288 |
| 15 | AFU3572 | 0.5D | B | 139L (LHD VEHICLES) | S/JOINT SJ46 |
| 15 | AFU3572 | 0.5D | B | 200R (RHD VEHICLES) | S/JOINT SJ66 |
| 16 | YPL10002 | 1.5D | B | 499 (LEGACY ALL CCT) | C1398 |
| 17 | AFU3572 | 0.5D | WY | 499 (LEGACY ALL CCT) | C0091 |
| 18 | AFU3572 | 0.5D | BW | 200R (RHD VEHICLES) | C1040R |
| 18 | AFU3572 | 0.5D | BW | 139L (LHD VEHICLES) | C1040L |
| 20 | AFU3572 | 0.5D | BW | 200R (RHD VEHICLES) | C0026R |
| 20 | AFU3572 | 0.5D | BW | 139L (LHD VEHICLES) | C0026L |

### C0289 — Header

- **Location:** Behind center of Instrument panel
- **Housing part no.:** YQC10002 | **Colour:** GREY | **Cavities:** 20WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10002 | 1.5D | B | 248 (WINDOW LIFT FRONT) | C0321 |
| 2 | YPL10002 | 1.5D | B | 248 (WINDOW LIFT FRONT) | C0242 |
| 3 | YPL10002 | 1.5D | B | 247L (WINDOW LIFT) | C3416L |
| 3 | YPL10002 | 1.5D | B | 247R (WINDOW LIFT) | C3416R |
| 3 | YPL10002 | 1.5D | B | 95L (WIPERS & WASHERS) | C3416L |
| 3 | YPL10002 | 1.5D | B | 95R (WIPERS & WASHERS) | C3416R |
| 4 | YPL10002 | 1.5D | B | 499 (LEGACY ALL CCT) | C0550 |
| 5 | AFU3572 | 0.5D | B | 139L (LHD VEHICLES) | S/JOINT SJ18 |
| 5 | AFU3572 | 0.5D | B | 200R (RHD VEHICLES) | S/JOINT SJ19 |
| 6 | AFU3572 | 0.5D | B | 767R (CENTRAL DOOR LOCKING) | C0460 |
| 6 | AFU3572 | 0.5D | B | 767L (CENTRAL DOOR LOCKING) | C0459 |
| 7 | AFU3572 | 0.5D | B | 766R (COLD CLIMATE PACK) | C1624R |
| 7 | AFU3572 | 0.5D | B | 766L (COLD CLIMATE PACK) | C1624L |
| 8 | AFU3572 | 0.5D | B | 766L (COLD CLIMATE PACK) | C0994L |
| 8 | AFU3572 | 0.5D | B | 766R (COLD CLIMATE PACK) | C0994R |
| 9 | AFU3560 | 1.0D | B | 499 (LEGACY ALL CCT) | C0089 |
| 10 | YPL10002 | 2.0D | B | 200R (RHD VEHICLES) | C0030 |
| 10 | YPL10002 | 2.0D | B | 139L (LHD VEHICLES) | C1510 |
| 11 | YPL10002 | 1.5D | B | 200R (RHD VEHICLES) | C0303R |
| 11 | YPL10002 | 1.5D | B | 139L (LHD VEHICLES) | C0303L |
| 12 | YPL10002 | 2.0D | B | 499 (LEGACY ALL CCT) | C0550 |
| 13 | AFU3572 | 0.5D | B | 107 (HEADLAMP LEVEL (MANUAL)) | C0093 |
| 14 | AFU3572 | 0.5D | B | 200R (RHD VEHICLES) | C1741 |
| 14 | AFU3572 | 0.5D | B | 139L (LHD VEHICLES) | C0064 |
| 15 | AFU3572 | 0.5D | B | 200R (RHD VEHICLES) | C0536R |
| 15 | AFU3572 | 0.5D | B | 139L (LHD VEHICLES) | C0536L |
| 16 | AFU3572 | 0.5D | B | 200R (RHD VEHICLES) | C0282R |
| 16 | AFU3572 | 0.5D | B | 139L (LHD VEHICLES) | C0282L |
| 17 | AFU3572 | 0.5D | B | 139L (LHD VEHICLES) | C0100 |
| 18 | AFU3572 | 0.5D | B | 200R (RHD VEHICLES) | C0031R |
| 18 | AFU3572 | 0.5D | B | 139L (LHD VEHICLES) | C0031L |
| 20 | YPL10002 | 1.5D | B | 499 (LEGACY ALL CCT) | C0550 |

### C0303L — ECU-Delay-Windscreen-wiper

- **Location:** Behind LH side of Instrument panel — LHD condition illustrated
- **Housing part no.:** YPP10001 | **Colour:** BLACK | **Cavities:** 9WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AGU1113 | 1.5D | WG | 139L (LHD VEHICLES) | C1740 |
| 2 | AFU3173 | 2.0D | YLG | 139L (LHD VEHICLES) | C1740 |
| 4 | AFU3173 | 1.5D | B | 139L (LHD VEHICLES) | C0289 |
| 5 | AFU3173 | 2.0D | NLG | 139L (LHD VEHICLES) | C1510 |
| 6 | AFU3173 | 1.5D | LGB | 139L (LHD VEHICLES) | C0285 |
| 8 | AFU3173 | 2.0D | WG | 139L (LHD VEHICLES) | S/JOINT SJ45 |

### C0303R — ECU-Delay-Windscreen-wiper

- **Location:** Behind RH side of Instrument panel — RHD condition illustrated
- **Housing part no.:** YPP10001 | **Colour:** BLACK | **Cavities:** 9WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AGU1113 | 1.5D | WG | 200R (RHD VEHICLES) | C0278 |
| 2 | AFU3173 | 2.0D | YLG | 200R (RHD VEHICLES) | C0278 |
| 4 | AFU3173 | 1.5D | B | 200R (RHD VEHICLES) | C0289 |
| 5 | AFU3173 | 2.0D | NLG | 200R (RHD VEHICLES) | C0030 |
| 6 | AFU3173 | 1.5D | LGB | 200R (RHD VEHICLES) | C0285 |
| 8 | AFU3173 | 2.0D | WG | 200R (RHD VEHICLES) | S/JOINT SJ32 |

### C0306 — Differential lock unit

- **Location:** Top of transfer box
- **Housing part no.:** AFU3584 | **Colour:** NATURAL | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | DBP8550 | 0.5D | BU | 151R (NO ABS) | C1040R |
| 1 | DBP8550 | 0.5D | BU | 151L (NO ABS) | C1040L |
| 1 | DBP8550 | 0.5D | BU | 9 (ABS LH) | S/JOINT SJ37 |
| 1 | DBP8550 | 0.5D | BU | 10 (ABS RH) | S/JOINT SJ53 |
| 2 | DBP8550 | 0.5D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ11 |

### C0308 — Rear Speaker-RH

- **Location:** Behind RH rear trim panel
- **Housing part no.:** AFU4521 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU4522 | 0.5D | BG | 771 (110 PUMA ENGINE) | C1759 |
| 1 | AFU4522 | 0.5D | BG | 770 (90 PUMA ENGINE) | C0390 |

### C0309 — Rear Speaker-RH

- **Location:** Behind RH rear trim panel
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5D | BU | 771 (110 PUMA ENGINE) | C1759 |
| 1 | AFU3262 | 0.5D | BU | 770 (90 PUMA ENGINE) | C0390 |

### C0310 — Rear Speaker-LH

- **Location:** Base of 'D' post LH side
- **Housing part no.:** AFU4521 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU4522 | 0.5D | BY | 771 (110 PUMA ENGINE) | C1759 |
| 1 | AFU4522 | 0.5D | BY | 770 (90 PUMA ENGINE) | C0390 |

### C0311 — Rear Speaker-LH

- **Location:** Base of 'D' post LH side
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5D | BO | 771 (110 PUMA ENGINE) | C1759 |
| 1 | AFU3262 | 0.5D | BO | 770 (90 PUMA ENGINE) | C0390 |

### C0321 — Switch-Window-Front-LH

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC113220 | **Colour:** WHITE | **Cavities:** 6WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3753 | 1.5D | B | 248 (WINDOW LIFT FRONT) | C0289 |
| 2 | AFU3753 | 1.5D | RG | 247L (WINDOW LIFT) | C0582L |
| 2 | AFU3753 | 1.5D | RG | 247R (WINDOW LIFT) | C0582R |
| 3 | AFU3753 | 1.5D | U | 247R (WINDOW LIFT) | C0463R |
| 3 | AFU3753 | 1.5D | U | 247L (WINDOW LIFT) | C0463L |
| 4 | AFU3753 | 1.5D | R | 247R (WINDOW LIFT) | C0463R |
| 4 | AFU3753 | 1.5D | R | 247L (WINDOW LIFT) | C0463L |
| 6 | AFU3752 | 0.5D | RO | 248 (WINDOW LIFT FRONT) | C0286 |

### C0322 — Passenger door harness to main harness

- **Location:** RH 'A' post
- **Housing part no.:** AFU3584 | **Colour:** NATURAL | **Cavities:** 2WY
- **Harness:** DOORS FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ10008 | 2.0D | R | 895 (WINDOW LIFT PASSENGER) | C0326 |
| 2 | YPJ10008 | 2.0D | U | 895 (WINDOW LIFT PASSENGER) | C0326 |

### C0326 — Motor-Window-Front

- **Location:** Behind front door trim panel
- **Housing part no.:** YPC500150 | **Colour:** GREY | **Cavities:** 2WY
- **Harness:** DOORS FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500150 | 2.0D | U | 895 (WINDOW LIFT PASSENGER) | C0322 |
| 2 | YPL500150 | 2.0D | R | 895 (WINDOW LIFT PASSENGER) | C0322 |

### C0327 — Motor-Central door-locking-Passenger

- **Location:** Behind passenger door trim panel
- **Housing part no.:** YPC500140 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** DOORS FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL000080 | 0.75D | K | 893 (CDL PASSENGER) | C0338 |
| 2 | YPL000080 | 0.75D | O | 893 (CDL PASSENGER) | C0338 |

### C0336 — Driver door harness to main harness

- **Location:** RH 'A' post
- **Housing part no.:** YPC110750 | **Colour:** BLACK | **Cavities:** 4WY
- **Harness:** DOORS FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ100640 | 0.75D | O | 892 (CDL DRIVER) | C0342 |
| 2 | YPJ100640 | 0.75D | K | 892 (CDL DRIVER) | C0342 |
| 3 | YPJ100620 | 0.5D | B | 892 (CDL DRIVER) | C0342 |
| 4 | YPJ100620 | 0.5D | YK | 892 (CDL DRIVER) | C0342 |

### C0338 — Driver door harness to main harness

- **Location:** RH 'A' post
- **Housing part no.:** YPC110710 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** DOORS FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ100640 | 0.75D | O | 893 (CDL PASSENGER) | C0327 |
| 2 | YPJ100640 | 0.75D | K | 893 (CDL PASSENGER) | C0327 |

### C0340 — Front Speaker-LH

- **Location:** Instrument panel-left-lower
- **Housing part no.:** AFU4521 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AGU1318 | 0.5D | BW | 769 (RADIO) | C0092 |
| 1 | AGU1318 | 0.5D | BW | 769 (RADIO) | C0530 |

### C0342 — Motor-Central door-locking-Driver

- **Location:** Behind driver door trim panel
- **Housing part no.:** YPC500130 | **Colour:** BLACK | **Cavities:** 4WY
- **Harness:** DOORS FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL000080 | 0.75D | K | 892 (CDL DRIVER) | C0336 |
| 2 | YPL000080 | 0.75D | O | 892 (CDL DRIVER) | C0336 |
| 3 | YPL000080 | 0.5D | YK | 892 (CDL DRIVER) | C0336 |
| 4 | YPL000080 | 0.5D | B | 892 (CDL DRIVER) | C0336 |

### C0355 — Lamp-Interior-Front

- **Location:** Front of headlining in the center
- **Housing part no.:** YPC10026 | **Colour:** NATURAL | **Cavities:** 3WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10003 | 1.0D | PW | 902 (90 CWS) | CTAP |
| 1 | YPL10003 | 1.0D | PW | 903 (110 CWS) | CTAP |
| 1 | YPL10003 | 1.0D | PW | 904 (INTERIOR LAMPS FRONT) | C0259 |
| 3 | YPL10003 | 1.0D | PN | 902 (90 CWS) | CTAP |
| 3 | YPL10003 | 1.0D | PN | 903 (110 CWS) | CTAP |
| 3 | YPL10003 | 1.0D | PN | 904 (INTERIOR LAMPS FRONT) | C0259 |

### C0356 — Lamp-Interior-Rear

- **Location:** Rear of headlining
- **Housing part no.:** YPC10026 | **Colour:** NATURAL | **Cavities:** 3WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10003 | 1.0D | PW | 903 (110 CWS) | C0259 |
| 3 | YPL10003 | 1.0D | PN | 903 (110 CWS) | C0259 |

### C0357 — Lamp-Interior-Rear

- **Location:** Rear of headlining
- **Housing part no.:** YPC10026 | **Colour:** NATURAL | **Cavities:** 3WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10003 | 1.0D | PW | 902 (90 CWS) | C0259 |
| 3 | YPL10003 | 1.0D | PN | 902 (90 CWS) | C0259 |

### C0359 — Sensor-Ultrasonic

- **Location:** Behind headlining top of RH 'B' post
- **Housing part no.:** YPC10199 | **Colour:** BLACK | **Cavities:** 4WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3317 | 0.5D | BN | 901 (ULTRASONIC CANTRAIL) | C0259 |
| 2 | AFU3317 | 0.5D | B | 901 (ULTRASONIC CANTRAIL) | C0259 |
| 3 | AFU3317 | 0.5D | WB | 901 (ULTRASONIC CANTRAIL) | C0259 |

### C0361 — Earth-Radio

- **Location:** Behind center of Instrument panel
- **Housing part no.:** YPG900270 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 1.0D | B | 499 (LEGACY ALL CCT) | C0098 |

### C0369 — Front Speaker-RH

- **Location:** Instrument panel-right-lower
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ADU9566 | 0.5D | BR | 769 (RADIO) | C0531 |
| 1 | ADU9566 | 0.5D | BR | 769 (RADIO) | C0092 |

### C0376 — Main harness to chassis harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC803280 | **Colour:** GREY | **Cavities:** 24WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500450 | 2.5D | P | 499 (LEGACY ALL CCT) | C3766 |
| 2 | YPL500360 | 0.5D | BU | 192 (REAR SPEAKERS) | C0092 |
| 3 | YPL500360 | 0.5D | BO | 192 (REAR SPEAKERS) | C0092 |
| 5 | YPL500360 | 0.75D | RB | 499 (LEGACY ALL CCT) | C0288 |
| 6 | YPL500360 | 0.75D | GO | 139L (LHD VEHICLES) | C1040L |
| 6 | YPL500360 | 0.75D | GO | 200R (RHD VEHICLES) | C1040R |
| 7 | YPL500360 | 0.75D | YP | 139L (LHD VEHICLES) | C1040L |
| 7 | YPL500360 | 0.75D | YP | 200R (RHD VEHICLES) | C1040R |
| 8 | YPL500510 | 1.0D | RY | 200R (RHD VEHICLES) | S/JOINT SJ48 |
| 8 | YPL500510 | 1.0D | GN | 139L (LHD VEHICLES) | S/JOINT SJ49 |
| 9 | YPL500510 | 1.0D | RY | 499 (LEGACY ALL CCT) | S/JOINT SJ48 |
| 10 | YPL500510 | 1.0D | GR | 499 (LEGACY ALL CCT) | C0287 |
| 11 | YPL500510 | 1.0D | GW | 499 (LEGACY ALL CCT) | C0287 |
| 12 | YPL500520 | 1.5D | GP | 1 (ABS) | S/JOINT SJ51 |
| 12 | YPL500520 | 1.5D | GP | 151 (NO ABS) | C0288 |
| 13 | YPL500450 | 2.5D | NS | 254 (ENGINE MANAGEMENT DIESEL) | C3764 |
| 14 | YPL500360 | 0.5D | BG | 192 (REAR SPEAKERS) | C0092 |
| 15 | YPL500360 | 0.5D | BY | 192 (REAR SPEAKERS) | C0092 |
| 16 | YPL500360 | 0.75D | RO | 499 (LEGACY ALL CCT) | S/JOINT SJ50 |
| 17 | YPL500360 | 0.5D | BG | 499 (LEGACY ALL CCT) | C0079 |
| 21 | YPL500510 | 1.0D | RY | 139L (LHD VEHICLES) | S/JOINT SJ48 |
| 21 | YPL500510 | 1.0D | GN | 200R (RHD VEHICLES) | S/JOINT SJ49 |
| 22 | YPL500510 | 1.0D | GN | 499 (LEGACY ALL CCT) | S/JOINT SJ49 |
| 23 | YPL500520 | 1.5D | WB | 499 (LEGACY ALL CCT) | C3766 |
| 24 | YPL500430 | 0.5D | WG | 499 (LEGACY ALL CCT) | S/JOINT SJ33 |

### C0381 — Heated rear window (HRW)

- **Location:** Rear screen - lower
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** TAILDOOR HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ADU9566 | 1.5D | WB | 111 (HEATED REAR SCREEN) | C1102 |

### C0382 — Heated rear window (HRW)

- **Location:** Rear screen - lower
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** TAILDOOR HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ADU9566 | 1.0D | B | 193 (WIPERS & WASHERS REAR) | S/JOINT SJ1 |
| 1 | ADU9566 | 1.0D | B | 1053 (HEATED REAR SCREEN NO REAR WASH WIPE) | C1102 |

### C0388 — Motor-Wiper-Rear screen

- **Location:** Center of taildoor, behind trim panel
- **Housing part no.:** YPC106820 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** TAILDOOR HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ADU7950 | 1.0D | B | 193 (WIPERS & WASHERS REAR) | S/JOINT SJ1 |
| 2 | ADU7950 | 1.0D | RLG | 193 (WIPERS & WASHERS REAR) | C0124 |

### C0390 — Chassis harness to main harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC803300 | **Colour:** GREY | **Cavities:** 24WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ500310 | 2.5D | P | 770 (90 PUMA ENGINE) | C0929 |
| 2 | YPJ800250 | 0.5D | BU | 770 (90 PUMA ENGINE) | C0309 |
| 3 | YPJ800250 | 0.5D | BO | 770 (90 PUMA ENGINE) | C0311 |
| 5 | YPJ800250 | 0.75D | RB | 770 (90 PUMA ENGINE) | S/JOINT SJ12 |
| 6 | YPJ800250 | 0.75D | GO | 770 (90 PUMA ENGINE) | C0114 |
| 7 | YPJ800250 | 0.75D | YP | 770 (90 PUMA ENGINE) | C0114 |
| 8 | YPJ500140 | 1.5D | S | 770 (90 PUMA ENGINE) | C2119 |
| 9 | YPJ500140 | 1.5D | RY | 770 (90 PUMA ENGINE) | C0929 |
| 10 | YPJ500160 | 0.75D | GR | 770 (90 PUMA ENGINE) | S/JOINT SJ10 |
| 11 | YPJ500140 | 1.5D | GW | 770 (90 PUMA ENGINE) | S/JOINT SJ11 |
| 12 | YPJ500140 | 1.5D | GP | 770 (90 PUMA ENGINE) | S/JOINT SJ14 |
| 13 | YPJ500310 | 2.5D | NS | 770 (90 PUMA ENGINE) | C0114 |
| 14 | YPJ800250 | 0.5D | BG | 770 (90 PUMA ENGINE) | C0308 |
| 15 | YPJ800250 | 0.5D | BY | 770 (90 PUMA ENGINE) | C0310 |
| 16 | YPJ800250 | 0.75D | RO | 770 (90 PUMA ENGINE) | S/JOINT SJ9 |
| 17 | YPJ800250 | 0.75D | BG | 770 (90 PUMA ENGINE) | C0704 |
| 21 | YPJ500140 | 1.5D | W | 770 (90 PUMA ENGINE) | C2122 |
| 22 | YPJ500140 | 1.5D | GN | 770 (90 PUMA ENGINE) | C0929 |
| 23 | YPJ500140 | 1.5D | WB | 770 (90 PUMA ENGINE) | C0704 |
| 24 | YPJ500220 | 1.0D | WG | 770 (90 PUMA ENGINE) | C0704 |

### C0411 — Engine control-module (ECM)

- **Location:** Rear RH side of engine compartment
- **Housing part no.:** YPC914120 | **Colour:** GREY | **Cavities:** 48WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL104080 | 0.75 | NU | 254 (ENGINE MANAGEMENT DIESEL) | C2467 |
| 2 | YPL104080 | 0.5 | UW | 254 (ENGINE MANAGEMENT DIESEL) | C0175 |
| 3 | YPL104080 | 0.5 | SU | 254 (ENGINE MANAGEMENT DIESEL) | C0272 |
| 4 | YPL104080 | 0.5 | NU | 254 (ENGINE MANAGEMENT DIESEL) | C0176 |
| 5 | YPL104080 | 0.75 | S | 254 (ENGINE MANAGEMENT DIESEL) | C0187 |
| 6 | YPL104080 | 0.5 | GW | 254 (ENGINE MANAGEMENT DIESEL) | C2251 |
| 7 | YPL104080 | 0.75 | UN | 254 (ENGINE MANAGEMENT DIESEL) | C2467 |
| 8 | YPL104080 | 0.5 | YP | 254 (ENGINE MANAGEMENT DIESEL) | C0175 |
| 9 | YPL104080 | 0.5 | GP | 254 (ENGINE MANAGEMENT DIESEL) | C0272 |
| 10 | YPL104080 | 0.5 | GW | VNT | C2519 |
| 11 | YPL801980 | 1.5 | UO | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ3 |
| 12 | YPL801980 | 1.5 | SY | I4 | C0523 |
| 13 | YPL104080 | 0.5 | WO | VNT | C2519 |
| 14 | YPL104080 | 0.5 | GP | 254 (ENGINE MANAGEMENT DIESEL) | C1558 |
| 15 | YPL104080 | 0.75 | OG | 254 (ENGINE MANAGEMENT DIESEL) | C0176 |
| 16 | YPL104080 | 0.5 | S | 254 (ENGINE MANAGEMENT DIESEL) | C0175 |
| 17 | YPL104080 | 0.5 | PN | VNT | C2519 |
| 18 | YPL104080 | 0.5 | Y | 254 (ENGINE MANAGEMENT DIESEL) | C2256 |
| 19 | YPL104080 | 0.75 | NY | 254 (ENGINE MANAGEMENT DIESEL) | C2257 |
| 20 | YPL104080 | 0.5 | OB | 254 (ENGINE MANAGEMENT DIESEL) | C1558 |
| 21 | YPL104080 | 0.75 | OS | 254 (ENGINE MANAGEMENT DIESEL) | C2257 |
| 22 | YPL104080 | 0.5 | NG | 254 (ENGINE MANAGEMENT DIESEL) | C2256 |
| 23 | YPL801980 | 1.5 | U | I4 | C0525 |
| 24 | YPL801980 | 1.5 | YO | 254 (ENGINE MANAGEMENT DIESEL) | C0525 |
| 25 | YPL104080 | 0.75 | UO | 254 (ENGINE MANAGEMENT DIESEL) | C3356 |
| 26 | YPL104080 | 0.5 | SW | 254 (ENGINE MANAGEMENT DIESEL) | C0272 |
| 28 | YPL104080 | 0.5 | UG | 254 (ENGINE MANAGEMENT DIESEL) | C1558 |
| 29 | YPL104080 | 0.75 | OU | 254 (ENGINE MANAGEMENT DIESEL) | C2467 |
| 30 | YPL104080 | 0.5 | G | 254 (ENGINE MANAGEMENT DIESEL) | C0053 |
| 31 | YPL104080 | 0.5 | G | 254 (ENGINE MANAGEMENT DIESEL) | C2251 |
| 32 | YPL104080 | 0.5 | YP | 254 (ENGINE MANAGEMENT DIESEL) | C0168 |
| 34 | YPL104080 | 0.75 | OB | 254 (ENGINE MANAGEMENT DIESEL) | C0176 |
| 35 | YPL801980 | 1.5 | YU | 254 (ENGINE MANAGEMENT DIESEL) | C0522 |
| 36 | YPL801980 | 1.5 | PS | I4 | C0524 |
| 40 | YPL104080 | 0.75 | GP | 254 (ENGINE MANAGEMENT DIESEL) | C2257 |
| 41 | YPL104080 | 0.75 | W | VNT | C2519 |
| 42 | YPL104080 | 0.75 | U | VNT | C2519 |
| 43 | YPL104080 | 0.75 | Y | 254 (ENGINE MANAGEMENT DIESEL) | C0175 |
| 44 | YPL104080 | 0.75 | UO | 254 (ENGINE MANAGEMENT DIESEL) | C0175 |
| 45 | YPL104080 | 0.75 | WP | 254 (ENGINE MANAGEMENT DIESEL) | C0272 |
| 46 | YPL104080 | 0.75 | YU | 254 (ENGINE MANAGEMENT DIESEL) | C0272 |
| 48 | YPL801980 | 1.5 | GU | 254 (ENGINE MANAGEMENT DIESEL) | C0522 |

### C0434 — Earth-ABS modulator

- **Location:** Rear RH side of engine compartment
- **Housing part no.:** YPG900260 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 2.5D | B | 9 (ABS LH) | C0501L |
| 1 | - | 2.5D | B | 10 (ABS RH) | C0501R |

### C0448 — Main harness to engine harness

- **Location:** LH side of transfer box
- **Housing part no.:** YPC908110 | **Colour:** BLACK | **Cavities:** 12WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500530 | 0.5D | YP | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |
| 2 | YPL500530 | 0.5D | B | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |
| 3 | YPL500480 | 1.5D | B | 14 (AIRCON) | S/JOINT SJ11 |
| 4 | YPL500480 | 2.5D | NR | 499 (LEGACY ALL CCT) | C3764 |
| 5 | YPL500530 | 0.5D | PS | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |
| 6 | YPL500530 | 0.5D | U | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |
| 7 | YPL500530 | 0.5D | RG | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ17 |
| 8 | YPL500530 | 0.5D | SP | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |
| 9 | YPL500480 | 1.5D | BG | 14 (AIRCON) | C3766 |
| 10 | YPL500470 | 0.75D | RG | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ17 |

### C0459 — Main harness to front door harness

- **Location:** LH 'A' post
- **Housing part no.:** YPC800590 | **Colour:** BLACK | **Cavities:** 4WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101510 | 0.75D | O | 767L (CENTRAL DOOR LOCKING) | S/JOINT SJ77 |
| 2 | YPL101510 | 0.75D | K | 767L (CENTRAL DOOR LOCKING) | S/JOINT SJ78 |
| 3 | YPL101500 | 0.5D | B | 767L (CENTRAL DOOR LOCKING) | C0289 |
| 4 | YPL101500 | 0.5D | YK | 767L (CENTRAL DOOR LOCKING) | C0061L |

### C0460 — Main harness to door harness

- **Location:** RH 'A' post
- **Housing part no.:** YPC800590 | **Colour:** BLACK | **Cavities:** 4WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101510 | 0.75D | O | 767R (CENTRAL DOOR LOCKING) | S/JOINT SJ77 |
| 2 | YPL101510 | 0.75D | K | 767R (CENTRAL DOOR LOCKING) | S/JOINT SJ78 |
| 3 | YPL101500 | 0.5D | B | 767R (CENTRAL DOOR LOCKING) | C0289 |
| 4 | YPL101500 | 0.5D | YK | 767R (CENTRAL DOOR LOCKING) | C0061R |

### C0461 — Main harness to front door harness

- **Location:** LH 'A' post
- **Housing part no.:** YPC500360 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101510 | 0.75D | O | 767R (CENTRAL DOOR LOCKING) | S/JOINT SJ77 |
| 2 | YPL101510 | 0.75D | K | 767R (CENTRAL DOOR LOCKING) | S/JOINT SJ78 |

### C0462 — Door harness to main harness

- **Location:** RH 'A' post
- **Housing part no.:** YPC500360 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101510 | 0.75D | O | 767L (CENTRAL DOOR LOCKING) | S/JOINT SJ77 |
| 2 | YPL101510 | 0.75D | K | 767L (CENTRAL DOOR LOCKING) | S/JOINT SJ78 |

### C0463L — Main harness to passenger door harness

- **Location:** LH 'A' post
- **Housing part no.:** AFU3635 | **Colour:** NATURAL | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10027 | 1.5D | R | 247L (WINDOW LIFT) | C0321 |
| 2 | YPL10027 | 1.5D | U | 247L (WINDOW LIFT) | C0321 |

### C0463R — Main harness to passenger door harness

- **Location:** LH 'A' post
- **Housing part no.:** AFU3635 | **Colour:** NATURAL | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10027 | 1.5D | R | 247R (WINDOW LIFT) | C0321 |
| 2 | YPL10027 | 1.5D | U | 247R (WINDOW LIFT) | C0321 |

### C0464 — Main harness to door harness

- **Location:** RH 'A' post
- **Housing part no.:** AFU3635 | **Colour:** NATURAL | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10027 | 1.5D | OR | 247R (WINDOW LIFT) | C0242 |
| 1 | YPL10027 | 1.5D | OR | 247L (WINDOW LIFT) | C0242 |
| 2 | YPL10027 | 1.5D | OU | 247R (WINDOW LIFT) | C0242 |
| 2 | YPL10027 | 1.5D | OU | 247L (WINDOW LIFT) | C0242 |

### C0476 — Glow plug

- **Location:** LH side of engine
- **Housing part no.:** CC1T-14463-CA | **Colour:**  | **Cavities:** 
- **Harness:** GLOWPLUG LINK HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 2.5D | SP | 254 (ENGINE MANAGEMENT DIESEL) | C3355 |

### C0477 — Glow plug

- **Location:** LH side of engine
- **Housing part no.:** CC1T-14463-CA | **Colour:**  | **Cavities:** 
- **Harness:** GLOWPLUG LINK HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 2.5D | UN | 254 (ENGINE MANAGEMENT DIESEL) | C3355 |

### C0478 — Glow plug

- **Location:** LH side of engine
- **Housing part no.:** CC1T-14463-CA | **Colour:**  | **Cavities:** 
- **Harness:** GLOWPLUG LINK HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 2.5D | PW | 254 (ENGINE MANAGEMENT DIESEL) | C3355 |

### C0479 — Glow plug

- **Location:** LH side of engine
- **Housing part no.:** CC1T-14463-DA | **Colour:**  | **Cavities:** 
- **Harness:** GLOWPLUG LINK HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 2.5D | YU | 254 (ENGINE MANAGEMENT DIESEL) | C3355 |

### C0488 — Main harness to roof harness

- **Location:** Headlining - Front RH side
- **Housing part no.:** YPC10534 | **Colour:** LIGHT GREY | **Cavities:** 10WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3560 | 1.0D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ13 |
| 2 | AFU3572 | 0.5D | PW | 22R (ANTI-THEFT ALARM) | C0061R |
| 2 | AFU3572 | 0.5D | PW | 22L (ANTI-THEFT ALARM) | C0061L |
| 3 | AFU3572 | 0.5D | PN | 499 (LEGACY ALL CCT) | S/JOINT SJ60 |
| 4 | AFU3572 | 0.5D | PU | 22 (ANTI-THEFT ALARM) | S/JOINT SJ54 |
| 5 | AFU3560 | 1.0D | K | 767 (CENTRAL DOOR LOCKING) | S/JOINT SJ78 |
| 6 | AFU3560 | 1.0D | O | 767 (CENTRAL DOOR LOCKING) | S/JOINT SJ77 |
| 8 | AFU3572 | 0.5D | BN | 22R (ANTI-THEFT ALARM) | C0061R |
| 8 | AFU3572 | 0.5D | BN | 22L (ANTI-THEFT ALARM) | C0061L |
| 9 | AFU3560 | 1.0D | B | 22 (ANTI-THEFT ALARM) | C1398 |
| 10 | AFU3572 | 0.5D | WB | 22R (ANTI-THEFT ALARM) | C0061R |
| 10 | AFU3572 | 0.5D | WB | 22L (ANTI-THEFT ALARM) | C0061L |

### C0489 — Tail lamp unit-RH

- **Location:** RH rear of vehicle
- **Housing part no.:** YPC10068 | **Colour:** BLACK | **Cavities:** 3WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 1.5D | B | 772 (130 PUMA ENGINE) | S/JOINT SJ26 |
| 1 | AFU3802 | 1.5D | B | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ4 |
| 2 | AFU3802 | 1.5D | GP | 772 (130 PUMA ENGINE) | S/JOINT SJ21 |
| 2 | AFU3802 | 1.5D | GP | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ5 |
| 3 | AFU3802 | 1.5D | RO | 772 (130 PUMA ENGINE) | S/JOINT SJ24 |
| 3 | AFU3802 | 1.5D | RO | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ8 |

### C0490 — Tail lamp unit-LH

- **Location:** LH rear of vehicle
- **Housing part no.:** YPC10068 | **Colour:** BLACK | **Cavities:** 3WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 1.5D | B | 772 (130 PUMA ENGINE) | S/JOINT SJ1 |
| 1 | AFU3802 | 1.5D | B | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ1 |
| 2 | AFU3802 | 1.5D | GP | 772 (130 PUMA ENGINE) | S/JOINT SJ21 |
| 2 | AFU3802 | 1.5D | GP | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ5 |
| 3 | AFU3802 | 0.75D | RB | 772 (130 PUMA ENGINE) | S/JOINT SJ23 |
| 3 | AFU3802 | 0.75D | RB | 985 (110 PUMA ENGINE HCPU) | C1759 |

### C0499 — Trailer pick-up

- **Location:** Behind towing bracket
- **Housing part no.:** YPC117930 | **Colour:** BLACK | **Cavities:** 7WY
- **Harness:** TOWING HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ASSEMBLY | 1.5D | GR | 499 (LEGACY ALL CCT) | C0718 |
| 2 | ASSEMBLY | 1.5D | RY | 499 (LEGACY ALL CCT) | C0439 |
| 3 | ASSEMBLY | 2.0D | B | 499 (LEGACY ALL CCT) | C0718 |
| 4 | ASSEMBLY | 1.5D | GW | 499 (LEGACY ALL CCT) | C0718 |
| 5 | ASSEMBLY | 1.5D | RO | 499 (LEGACY ALL CCT) | C0718 |
| 6 | ASSEMBLY | 1.5D | GP | 499 (LEGACY ALL CCT) | C0718 |
| 7 | ASSEMBLY | 2.0D | RB | 499 (LEGACY ALL CCT) | C0718 |

### C0501L — Modulator-ABS

- **Location:** Rear LH side of engine compartment
- **Housing part no.:** YPC804060 | **Colour:** BLACK | **Cavities:** 38WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL903260 | 4.0D | NR | 9 (ABS LH) | C3762 |
| 6 | YPL903300 | 0.5D | Y | 9 (ABS LH) | C0517 |
| 7 | YPL903300 | 0.5D | BW | 9 (ABS LH) | C1040L |
| 13 | YPL903260 | 4.0D | B | 9 (ABS LH) | C0809 |
| 14 | YPL903300 | 0.5D | GB | 9 (ABS LH) | S/JOINT SJ72 |
| 16 | YPL903300 | 0.5D | RS | 9 (ABS LH) | C1040L |
| 18 | YPL903300 | 0.5D | UY | 9 (ABS LH) | C0517 |
| 19 | YPL903300 | 0.5D | W | 9 (ABS LH) | C0503 |
| 20 | YPL903300 | 0.5D | WY | 9 (ABS LH) | C0502 |
| 22 | YPL903300 | 0.5D | R | 9 (ABS LH) | C0516L |
| 24 | YPL903300 | 0.5D | GB | 9 (ABS LH) | C1656L |
| 25 | YPL903330 | 2.5D | NW | 9 (ABS LH) | C3762 |
| 26 | YPL903300 | 0.5D | UB | 9 (ABS LH) | S/JOINT SJ73 |
| 29 | YPL903300 | 0.5D | BU | 9 (ABS LH) | S/JOINT SJ37 |
| 30 | YPL903300 | 0.5D | GP | 9 (ABS LH) | S/JOINT SJ51 |
| 31 | YPL903300 | 0.5D | WG | 9 (ABS LH) | C0503 |
| 32 | YPL903300 | 0.75D | GO | 9 (ABS LH) | S/JOINT SJ34 |
| 33 | YPL903300 | 0.5D | W | 9 (ABS LH) | C0502 |
| 34 | YPL903300 | 0.5D | UR | 9 (ABS LH) | C0516L |
| 35 | YPL903300 | 0.5D | YS | 9 (ABS LH) | C1040L |
| 37 | YPL903300 | 0.5D | UB | 9 (ABS LH) | C1656L |
| 38 | YPL903330 | 2.5D | B | 9 (ABS LH) | C0434 |

### C0501R — Modulator-ABS

- **Location:** Rear RH side of engine compartment — RHD condition illustrated
- **Housing part no.:** YPC804060 | **Colour:** BLACK | **Cavities:** 38WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL903260 | 4.0D | BR | 10 (ABS RH) | C3762 |
| 6 | YPL903300 | 0.5D | Y | 10 (ABS RH) | C0517 |
| 7 | YPL903300 | 0.5D | BW | 10 (ABS RH) | C1040R |
| 13 | YPL903260 | 4.0D | B | 10 (ABS RH) | C0809 |
| 14 | YPL903300 | 0.5D | GB | 10 (ABS RH) | S/JOINT SJ75 |
| 16 | YPL903300 | 0.5D | RS | 10 (ABS RH) | C1040R |
| 18 | YPL903300 | 0.5D | UY | 10 (ABS RH) | C0517 |
| 19 | YPL903300 | 0.5D | W | 10 (ABS RH) | C0503 |
| 20 | YPL903300 | 0.5D | WY | 10 (ABS RH) | C0502 |
| 22 | YPL903300 | 0.5D | R | 10 (ABS RH) | C0516R |
| 24 | YPL903300 | 0.5D | GB | 10 (ABS RH) | C1656R |
| 25 | YPL903330 | 2.5D | NW | 10 (ABS RH) | C3762 |
| 26 | YPL903300 | 0.5D | UB | 10 (ABS RH) | S/JOINT SJ74 |
| 29 | YPL903300 | 0.5D | BU | 10 (ABS RH) | S/JOINT SJ53 |
| 30 | YPL903300 | 0.5D | GP | 10 (ABS RH) | S/JOINT SJ51 |
| 31 | YPL903300 | 0.5D | WG | 10 (ABS RH) | C0503 |
| 32 | YPL903300 | 0.75D | GO | 10 (ABS RH) | S/JOINT SJ63 |
| 33 | YPL903300 | 0.5D | W | 10 (ABS RH) | C0502 |
| 34 | YPL903300 | 0.5D | UR | 10 (ABS RH) | C0516R |
| 35 | YPL903300 | 0.5D | YS | 10 (ABS RH) | C1040R |
| 37 | YPL903300 | 0.5D | UB | 10 (ABS RH) | C1656R |
| 38 | YPL903330 | 2.5D | B | 10 (ABS RH) | C0434 |

### C0502 — Wheel speed Sensor-Rear-LH

- **Location:** RH side of transfer box
- **Housing part no.:** YPC500360 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101500 | 0.5D | WY | 9 (ABS LH) | C0501L |
| 1 | YPL101500 | 0.5D | WY | 10 (ABS RH) | C0501R |
| 2 | YPL101500 | 0.5D | W | 9 (ABS LH) | C0501L |
| 2 | YPL101500 | 0.5D | W | 10 (ABS RH) | C0501R |

### C0503 — Wheel speed Sensor-Rear-RH

- **Location:** RH side of transfer box
- **Housing part no.:** YPC500360 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101500 | 0.5D | WG | 9 (ABS LH) | C0501L |
| 1 | YPL101500 | 0.5D | WG | 10 (ABS RH) | C0501R |
| 2 | YPL101500 | 0.5D | W | 9 (ABS LH) | C0501L |
| 2 | YPL101500 | 0.5D | W | 10 (ABS RH) | C0501R |

### C0516L — Wheel speed Sensor-Front-LH

- **Location:** LH side of engine compartment
- **Housing part no.:** YPC500360 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101500 | 0.5D | R | 9 (ABS LH) | C0501L |
| 2 | YPL101500 | 0.5D | UR | 9 (ABS LH) | C0501L |

### C0516R — Wheel speed Sensor-Front-LH

- **Location:** LH side of engine compartment
- **Housing part no.:** YPC500360 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101500 | 0.5D | R | 10 (ABS RH) | C0501R |
| 2 | YPL101500 | 0.5D | UR | 10 (ABS RH) | C0501R |

### C0517 — Wheel speed Sensor-Front-RH

- **Location:** RH side of engine compartment
- **Housing part no.:** YPC500360 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101500 | 0.5D | Y | 10 (ABS RH) | C0501R |
| 1 | YPL101500 | 0.5D | Y | 9 (ABS LH) | C0501L |
| 2 | YPL101500 | 0.5D | UY | 10 (ABS RH) | C0501R |
| 2 | YPL101500 | 0.5D | UY | 9 (ABS LH) | C0501L |

### C0520 — Unit-Sounder-Alarm

- **Location:** Behind LH headlamp
- **Housing part no.:** YPC10070 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** WING LH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 1.0D | B | 295 (ALARM SOUNDER) | CTAP |
| 2 | AFU3802 | 1.0D | OB | 295 (ALARM SOUNDER) | C1265 |

### C0522 — Fuel injector-No.1

- **Location:** Top of engine
- **Housing part no.:** YPC913000 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 1.5 | YU | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 2 | - | 1.5 | GU | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |

### C0523 — Fuel injector-No.2

- **Location:** Top of engine
- **Housing part no.:** YPC913000 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 1.5 | UO | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ3 |
| 2 | - | 1.5 | SY | I4 | C0411 |

### C0524 — Fuel injector-No.3

- **Location:** Top of engine
- **Housing part no.:** YPC913000 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 1.5 | UO | I4 | S/JOINT SJ3 |
| 2 | - | 1.5 | PS | I4 | C0411 |

### C0525 — Fuel injector-No.4

- **Location:** Top of engine
- **Housing part no.:** YPC913000 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 1.5 | U | I4 | C0411 |
| 2 | - | 1.5 | YO | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |

### C0530 — Front Tweeter-LH

- **Location:** Instrument panel-left-upper
- **Housing part no.:** YPC800840 | **Colour:** BLACK | **Cavities:** 3WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500360 | 0.5D | BW | 769 (RADIO) | C0340 |
| 3 | YPL500360 | 0.5D | BN | 769 (RADIO) | C1492 |

### C0531 — Front Tweeter-RH

- **Location:** Instrument panel-right-upper
- **Housing part no.:** YPC800840 | **Colour:** BLACK | **Cavities:** 3WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500360 | 0.5D | BK | 769 (RADIO) | C1577 |
| 3 | YPL500360 | 0.5D | BR | 769 (RADIO) | C0369 |

### C0536L — Relay-Hazard-warning

- **Location:** Behind LH side of Instrument panel — LHD condition illustrated
- **Housing part no.:** YPP10001 | **Colour:** BLACK | **Cavities:** 9WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 2 | AFU3228 | 0.5D | LGP | 139L (LHD VEHICLES) | C1040L |
| 4 | AFU3228 | 0.5D | B | 139L (LHD VEHICLES) | C0289 |
| 6 | AFU3173 | 1.5D | LG | 139L (LHD VEHICLES) | C0096 |
| 8 | AFU3173 | 1.5D | LGN | 139L (LHD VEHICLES) | S/JOINT SJ79 |

### C0536R — Relay-Hazard-warning

- **Location:** Behind RH side of Instrument panel — RHD condition illustrated
- **Housing part no.:** YPP10001 | **Colour:** BLACK | **Cavities:** 9WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 2 | AFU3228 | 0.5D | LGP | 200R (RHD VEHICLES) | C1040R |
| 4 | AFU3228 | 0.5D | B | 200R (RHD VEHICLES) | C0289 |
| 6 | AFU3173 | 1.5D | LG | 200R (RHD VEHICLES) | C0096 |
| 8 | AFU3173 | 1.5D | LGN | 200R (RHD VEHICLES) | S/JOINT SJ44 |

### C0537 — Lamp-Side-Front-RH

- **Location:** Front of vehicle - RH side
- **Housing part no.:** YPC10187 | **Colour:** WHITE | **Cavities:** 2WY
- **Harness:** WING RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10062 | 0.5D | B | 107 (HEADLAMP LEVEL (MANUAL)) | CTAP |
| 1 | YPL10062 | 0.5D | B | 896 (BASIC) | CTAP |
| 1 | YPL10062 | 0.5D | B | 897 (MILITARY) | CTAP |
| 1 | AFU3802 | 1.0D | B | 898 (B.O. CIVILIAN) | CTAP |
| 2 | YPL10062 | 0.5D | RO | 899 (CIVILIAN) | C1267 |
| 2 | YPL10062 | 0.5D | RB | 897 (MILITARY) | C1267 |

### C0538 — Lamp-Side-Front-LH

- **Location:** Front of vehicle - LH side
- **Housing part no.:** YPC10187 | **Colour:** WHITE | **Cavities:** 2WY
- **Harness:** WING LH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10062 | 0.5D | B | 499 (LEGACY ALL CCT) | CTAP |
| 2 | YPL10062 | 0.5D | RB | 499 (LEGACY ALL CCT) | C1265 |

### C0543 — ECU-Lamp-Fog-guard-Rear

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC10002 | **Colour:** NATURAL | **Cavities:** 4WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10003 | 0.5D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ11 |
| 2 | YPL10003 | 1.0D | UP | 200R (RHD VEHICLES) | C0581R |
| 2 | YPL10003 | 1.0D | UP | 139L (LHD VEHICLES) | C0581L |
| 3 | YPL10003 | 1.0D | RY | 499 (LEGACY ALL CCT) | S/JOINT SJ48 |
| 4 | YPL10003 | 0.5D | BS | 200R (RHD VEHICLES) | C1741 |
| 4 | YPL10003 | 0.5D | BS | 139L (LHD VEHICLES) | C0064 |

### C0550 — Header-Earth

- **Location:** Behind center of Instrument panel
- **Housing part no.:** YPC10611 | **Colour:** LIGHT GREY | **Cavities:** 10WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10079 | 1.5D | B | 499 (LEGACY ALL CCT) | C0289 |
| 2 | YPL10080 | 2.5D | B | 766 (COLD CLIMATE PACK) | S/JOINT SJ20 |
| 3 | YPL10080 | 2.0D | B | 499 (LEGACY ALL CCT) | C0289 |
| 4 | YPL10079 | 1.5D | B | 499 (LEGACY ALL CCT) | C0289 |
| 6 | YPL10080 | 2.0D | B | 139L (LHD VEHICLES) | C1264L |
| 6 | YPL10080 | 2.0D | B | 200R (RHD VEHICLES) | C1264R |
| 7 | YPL10079 | 1.5D | B | 499 (LEGACY ALL CCT) | C1266 |
| 8 | YPL10080 | 2.0D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ13 |
| 9 | YPL10080 | 2.0D | B | 14 (AIRCON) | S/JOINT SJ14 |
| 10 | YPL10080 | 2.0D | B | 14 (AIRCON) | C0280A |

### C0556 — Ground point

- **Location:** Rear LH side of engine compartment
- **Housing part no.:** YPG900310 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 0.75D | B | 499 (LEGACY ALL CCT) | C0872 |

### C0557 — Ground point

- **Location:** RH side of transfer box
- **Housing part no.:** YPG900110 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 4.0D | B | 770 (90 PUMA ENGINE) | S/JOINT SJ2 |

### C0558 — Ground point

- **Location:** RH side of transfer box
- **Housing part no.:** YPG900120 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 4.0D | B | 770 (90 PUMA ENGINE) | S/JOINT SJ27 |

### C0559 — Ground point

- **Location:** Rear LH side of engine compartment
- **Housing part no.:** YPG900270 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 0.75D | B | 499 (LEGACY ALL CCT) | C0872 |

### C0564 — Ground point

- **Location:** RH side of transfer box
- **Housing part no.:** YPG900120 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 4.0D | B | 771 (110 PUMA ENGINE) | S/JOINT SJ28 |
| 1 | - | 4.0D | B | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ1 |

### C0565 — Ground point

- **Location:** RH side of transfer box
- **Housing part no.:** YPG900110 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 4.0D | B | 771 (110 PUMA ENGINE) | S/JOINT SJ3 |
| 1 | - | 4.0D | B | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ4 |

### C0570B — Junction box-Battery

- **Location:** Beneath RH Front seat
- **Housing part no.:** YQE800140 | **Colour:** BLACK | **Cavities:** ?WY
- **Harness:** ENGINE COMPARTMENT FUSE BOX HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 3 | YPJ800530 | 2.5D | NK | 499 (LEGACY ALL CCT) | C3767 |
| 4 | YPJ800530 | 2.5D | R | 499 (LEGACY ALL CCT) | S/JOINT SJ28 |
| 5 | YPJ900530 | 6.0D | R | 499 (LEGACY ALL CCT) | C0570C |
| 6 | YPJ800530 | 4.0D | NR | 499 (LEGACY ALL CCT) | C3769 |
| 7 | YPJ900530 | 6.0D | NW | 499 (LEGACY ALL CCT) | C3763 |
| 24 | YPJ800530 | 2.5D | NU | 499 (LEGACY ALL CCT) | S/JOINT SJ3 |
| 25 | YPL800530 | 4.0D | BR | 1 (ABS) | C3763 |
| 26 | YPJ800530 | 4.0D | N | 499 (LEGACY ALL CCT) | C3769 |
| 27 | YPJ900530 | 6.0D | R | 499 (LEGACY ALL CCT) | C0570C |
| 28 | YPJ900530 | 6.0D | YR | 499 (LEGACY ALL CCT) | C3763 |

### C0570C — Junction box-Battery

- **Location:** Beneath RH Front seat
- **Housing part no.:** YQE800150 | **Colour:** BLACK | **Cavities:** ?WY
- **Harness:** ENGINE COMPARTMENT FUSE BOX HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL802770 | 6.0D | R | 499 (LEGACY ALL CCT) | C0570B |
| 5 | YPL802760 | 2.5D | NO | 499 (LEGACY ALL CCT) | S/JOINT SJ8 |
| 6 | YPL802760 | 2.5D | NS | 254 (ENGINE MANAGEMENT DIESEL) | C0570G |
| 7 | YPL802750 | 1.5D | NO | 499 (LEGACY ALL CCT) | C0570F |
| 8 | YPL802750 | 1.5D | NS | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ69 |
| 9 | YPL802770 | 6.0D | R | 499 (LEGACY ALL CCT) | C0570B |
| 13 | YPL802760 | 2.5D | NW | 1 (ABS) | C3763 |
| 14 | YPL802760 | 2.5D | NP | 766 (COLD CLIMATE PACK) | C3765 |
| 15 | YPL802760 | 2.5D | NS | 14 (AIRCON) | S/JOINT SJ23 |
| 16 | YPL802760 | 2.5D | P | 499 (LEGACY ALL CCT) | C3767 |
| 17 | YPL802770 | 4.0D | W | 499 (LEGACY ALL CCT) | C3769 |
| 21 | YPL802750 | 1.0D | NS | 254 (ENGINE MANAGEMENT DIESEL) | C0570F |
| 22 | YPL802740 | 0.5D | WG | 499 (LEGACY ALL CCT) | C3767 |
| 23 | YPL802750 | 1.0D | LGP | 499 (LEGACY ALL CCT) | C3767 |
| 24 | YPL802740 | 0.5D | RG | 254 (ENGINE MANAGEMENT DIESEL) | C3767 |

### C0570D — Junction box-Battery

- **Location:** Beneath RH Front seat
- **Housing part no.:** YQE800150 | **Colour:** BLACK | **Cavities:** ?WY
- **Harness:** ENGINE COMPARTMENT FUSE BOX HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL802800 | 1.5D | NO | 499 (LEGACY ALL CCT) | C0570H |
| 5 | YPL802750 | 1.0D | G | 254 (ENGINE MANAGEMENT DIESEL) | C3767 |
| 6 | YPL802750 | 1.0D | RG | 499 (LEGACY ALL CCT) | C3767 |
| 7 | YPL802740 | 0.5D | NO | 14 (AIRCON) | S/JOINT SJ1 |

### C0570E — Junction box-Battery

- **Location:** Beneath RH Front seat
- **Housing part no.:** YQE800160 | **Colour:** RED | **Cavities:** ?WY
- **Harness:** ENGINE COMPARTMENT FUSE BOX HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL900350 | 1.0D | BS | 14 (AIRCON) | S/JOINT S22 |
| 2 | YPL900350 | 0.5D | BS | 14 (AIRCON) | C3767 |
| 3 | YPL900350 | 1.0D | U | 14 (AIRCON) | C3767 |
| 5 | YPL900350 | 1.0D | B | 14 (AIRCON) | S/JOINT S22 |
| 6 | YPL900350 | 0.75D | BS | 14 (AIRCON) | C3767 |
| 7 | YPL900360 | 0.5D | NO | 14 (AIRCON) | S/JOINT SJ1 |
| 8 | YPL900360 | 2.5D | NS | 14 (AIRCON) | S/JOINT SJ23 |
| 10 | YPL900360 | 1.5D | BG | 14 (AIRCON) | C3767 |

### C0570F — Junction box-Battery

- **Location:** Beneath RH Front seat
- **Housing part no.:** YQE800160 | **Colour:** RED | **Cavities:** ?WY
- **Harness:** ENGINE COMPARTMENT FUSE BOX HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL900350 | 0.5D | WB | 499 (LEGACY ALL CCT) | C3767 |
| 2 | YPL900350 | 1.0D | B | 499 (LEGACY ALL CCT) | S/JOINT S22 |
| 3 | YPL900360 | 1.5D | WB | 499 (LEGACY ALL CCT) | C3767 |
| 5 | YPL900360 | 1.5D | NO | 499 (LEGACY ALL CCT) | C0570C |
| 6 | YPL900350 | 0.5D | B | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT S22 |
| 7 | YPL900350 | 0.5D | RB | 254 (ENGINE MANAGEMENT DIESEL) | C3767 |
| 8 | YPL900350 | 1.0D | NS | 254 (ENGINE MANAGEMENT DIESEL) | C0570C |
| 10 | YPL900350 | 1.0D | WG | 499 (LEGACY ALL CCT) | C3767 |

### C0570G — Junction box-Battery

- **Location:** Beneath RH Front seat
- **Housing part no.:** YQE800160 | **Colour:** RED | **Cavities:** ?WY
- **Harness:** ENGINE COMPARTMENT FUSE BOX HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL900350 | 0.75D | U | 254 (ENGINE MANAGEMENT DIESEL) | C3767 |
| 2 | YPL900360 | 2.5D | NS | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ69 |
| 3 | YPL900360 | 2.5D | NS | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ69 |
| 5 | YPL900360 | 2.5D | NS | 254 (ENGINE MANAGEMENT DIESEL) | C3765 |
| 6 | YPL900370 | 4.0D | WR | 499 (LEGACY ALL CCT) | C3769 |
| 7 | YPL900350 | 0.75D | BO | 1 (ABS) | C3767 |
| 8 | YPL900360 | 2.5D | NS | 254 (ENGINE MANAGEMENT DIESEL) | C0570C |
| 10 | YPL900360 | 2.5D | NR | 499 (LEGACY ALL CCT) | C3765 |

### C0570H — Junction box-Battery

- **Location:** Beneath RH Front seat
- **Housing part no.:** YQE800160 | **Colour:** RED | **Cavities:** ?WY
- **Harness:** ENGINE COMPARTMENT FUSE BOX HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL900350 | 0.5D | UR | 499 (LEGACY ALL CCT) | S/JOINT SJ29 |
| 2 | YPL900360 | 2.5D | NO | 499 (LEGACY ALL CCT) | S/JOINT SJ8 |
| 3 | YPL900360 | 2.5D | NO | 499 (LEGACY ALL CCT) | S/JOINT SJ8 |
| 5 | YPL900360 | 2.5D | NO | 499 (LEGACY ALL CCT) | C3765 |
| 6 | YPL900350 | 0.5D | UR | 499 (LEGACY ALL CCT) | S/JOINT SJ29 |
| 7 | YPL900360 | 2.5D | R | 499 (LEGACY ALL CCT) | S/JOINT SJ28 |
| 8 | YPL900360 | 2.5D | R | 499 (LEGACY ALL CCT) | S/JOINT SJ28 |
| 10 | YPL900360 | 1.5D | NO | 499 (LEGACY ALL CCT) | C0570D |

### C0570J — Junction box-Battery

- **Location:** Beneath RH Front seat
- **Housing part no.:** YQE800160 | **Colour:** RED | **Cavities:** ?WY
- **Harness:** ENGINE COMPARTMENT FUSE BOX HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL900350 | 0.5D | UB | 14 (AIRCON) | C3767 |
| 2 | YPL900350 | 0.5D | NO | 14 (AIRCON) | S/JOINT SJ1 |
| 3 | YPL900360 | 2.5D | NS | 14 (AIRCON) | S/JOINT SJ23 |
| 5 | YPL900360 | 2.5D | BG | 14 (AIRCON) | C3765 |
| 6 | YPL900350 | 0.75D | B | 499 (LEGACY ALL CCT) | S/JOINT S22 |
| 7 | YPL900360 | 2.5D | U | 499 (LEGACY ALL CCT) | C3765 |
| 8 | YPL900360 | 2.5D | NU | 499 (LEGACY ALL CCT) | S/JOINT SJ3 |
| 10 | YPL900360 | 2.5D | UR | 499 (LEGACY ALL CCT) | C3765 |

### C0580L — Junction box-Central

- **Location:** Behind LH side of Instrument panel — LHD condition illustrated
- **Housing part no.:** YQE102850 | **Colour:** BLACK | **Cavities:** 20WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPF100750 | 4.0D | W | 139L (LHD VEHICLES) | S/JOINT SJ3 |
| 2 | YPL102460 | 0.5D | WG | 22L (ANTI-THEFT ALARM) | C0285 |
| 4 | YPL102460 | 1.0D | WG | 139L (LHD VEHICLES) | C0096 |
| 6 | YPL102470 | 1.5D | GO | 139L (LHD VEHICLES) | C0075L |
| 8 | YPL102460 | 0.5D | WG | 139L (LHD VEHICLES) | C0285 |
| 9 | YPF100790 | 4.0D | W | 139L (LHD VEHICLES) | S/JOINT SJ3 |
| 10 | YPL102460 | 0.75D | W | 139L (LHD VEHICLES) | C3565 |
| 12 | YPL102460 | 0.75D | GO | 9 (ABS LH) | S/JOINT SJ34 |
| 14 | YPL102460 | 1.0D | WG | 14L (AIRCON) | C0275 |
| 15 | YPF100790 | 4.0D | N | 139L (LHD VEHICLES) | C3768 |
| 16 | YPL102470 | 1.5D | PN | 22L (ANTI-THEFT ALARM) | S/JOINT SJ36 |
| 18 | YPL102470 | 1.5D | PN | 768L (ALARM/CENTRAL DOOR LOCKING) | C0061L |
| 20 | YPL102470 | 1.5D | NP | 139L (LHD VEHICLES) | C1739 |

### C0580R — Junction box-Central

- **Location:** Behind RH side of Instrument panel — RHD condition illustrated
- **Housing part no.:** YQE102850 | **Colour:** BLACK | **Cavities:** 20WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPF100750 | 4.0D | W | 200R (RHD VEHICLES) | S/JOINT SJ4 |
| 2 | YPL102460 | 0.5D | WG | 22R (ANTI-THEFT ALARM) | C0285 |
| 4 | YPL102460 | 1.0D | WG | 200R (RHD VEHICLES) | C0096 |
| 6 | YPL102470 | 1.5D | GO | 200R (RHD VEHICLES) | C0075R |
| 8 | YPL102460 | 0.5D | WG | 200R (RHD VEHICLES) | C0285 |
| 11 | YPL900280 | 4.0D | W | 200R (RHD VEHICLES) | S/JOINT SJ4 |
| 12 | YPL102460 | 0.75D | GO | 10 (ABS RH) | S/JOINT SJ63 |
| 14 | YPL102460 | 1.0D | WG | 14R (AIRCON) | C0275 |
| 15 | YPF100790 | 4.0D | N | 200R (RHD VEHICLES) | C3768 |
| 16 | YPL102470 | 1.5D | PN | 22R (ANTI-THEFT ALARM) | S/JOINT SJ36 |
| 18 | YPL102470 | 1.5D | PN | 768R (ALARM/CENTRAL DOOR LOCKING) | C0061R |
| 20 | YPL102470 | 1.5D | NP | 200R (RHD VEHICLES) | C1042 |

### C0581L — Junction box-Central

- **Location:** Behind LH side of Instrument panel — LHD condition illustrated
- **Housing part no.:** YQE102850 | **Colour:** BLACK | **Cavities:** 20WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPF100740 | 1.5D | R | 139L (LHD VEHICLES) | C1082 |
| 2 | YPL102460 | 1.0D | RB | 139L (LHD VEHICLES) | C0288 |
| 4 | YPL102460 | 1.0D | RO | 139L (LHD VEHICLES) | S/JOINT SJ50 |
| 6 | YPL102460 | 1.0D | RO | 139L (LHD VEHICLES) | C0286 |
| 7 | YPL102480 | 4.0D | NS | 95L (WIPERS & WASHERS) | C3416L |
| 7 | YPL102480 | 4.0D | NS | 247L (WINDOW LIFT) | S/JOINT SJ16 |
| 8 | YPL102460 | 1.0D | WG | 139L (LHD VEHICLES) | S/JOINT SJ33 |
| 9 | YPF100730 | 1.5D | UR | 139L (LHD VEHICLES) | C1739 |
| 10 | YPL102470 | 1.5D | UB | 139L (LHD VEHICLES) | C1266 |
| 12 | YPL102470 | 1.5D | UK | 139L (LHD VEHICLES) | C1264L |
| 13 | YPF100730 | 2.0D | UW | 139L (LHD VEHICLES) | C1739 |
| 14 | YPL102470 | 1.5D | UO | 139L (LHD VEHICLES) | C1266 |
| 16 | YPL102470 | 1.5D | US | 139L (LHD VEHICLES) | S/JOINT SJ41 |
| 17 | YPL102470 | 2.0D | U | 139L (LHD VEHICLES) | S/JOINT SJ38 |
| 18 | YPL102460 | 1.0D | UP | 139L (LHD VEHICLES) | C0543 |
| 19 | YPL102470 | 1.5D | PB | 22L (ANTI-THEFT ALARM) | C0287 |
| 20 | YPL102460 | 1.0D | OR | 22L (ANTI-THEFT ALARM) | C0731L |

### C0581R — Junction box-Central

- **Location:** Behind RH side of Instrument panel — RHD condition illustrated
- **Housing part no.:** YQE102850 | **Colour:** BLACK | **Cavities:** 20WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPF100740 | 1.5D | R | 200R (RHD VEHICLES) | C0041 |
| 2 | YPL102460 | 1.0D | RB | 200R (RHD VEHICLES) | C0288 |
| 4 | YPL102460 | 1.0D | RO | 200R (RHD VEHICLES) | S/JOINT SJ50 |
| 6 | YPL102460 | 1.0D | RO | 200R (RHD VEHICLES) | C0286 |
| 7 | YPL102480 | 4.0D | NS | 247R (WINDOW LIFT) | S/JOINT SJ15 |
| 7 | YPL102480 | 4.0D | NS | 95R (WIPERS & WASHERS) | C3416R |
| 8 | YPL102460 | 1.0D | WG | 200R (RHD VEHICLES) | S/JOINT SJ33 |
| 9 | YPF100730 | 1.5D | UR | 200R (RHD VEHICLES) | C1042 |
| 10 | YPL102470 | 1.5D | UB | 200R (RHD VEHICLES) | C1266 |
| 12 | YPL102470 | 1.5D | UK | 200R (RHD VEHICLES) | C1264R |
| 13 | YPF100730 | 2.0D | UW | 200R (RHD VEHICLES) | C1042 |
| 14 | YPL102470 | 1.5D | UO | 200R (RHD VEHICLES) | S/JOINT SJ64 |
| 16 | YPL102470 | 1.5D | US | 200R (RHD VEHICLES) | C1264R |
| 17 | YPL102470 | 2.5D | U | 200R (RHD VEHICLES) | S/JOINT SJ61 |
| 18 | YPL102460 | 1.0D | UP | 200R (RHD VEHICLES) | C0543 |
| 19 | YPL102470 | 1.5D | PS | 22R (ANTI-THEFT ALARM) | C0287 |
| 20 | YPL102460 | 1.0D | OR | 22R (ANTI-THEFT ALARM) | C0731R |

### C0582L — Junction box-Central

- **Location:** Behind LH side of Instrument panel — LHD condition illustrated
- **Housing part no.:** YQE102850 | **Colour:** BLACK | **Cavities:** 20WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 3 | YPF100750 | 4.0D | NS | 247L (WINDOW LIFT) | S/JOINT SJ16 |
| 4 | YPL102460 | 1.0D | LGW | 766L (COLD CLIMATE PACK) | C0249 |
| 6 | YPL102460 | 1.0D | LGW | 766L (COLD CLIMATE PACK) | C0250 |
| 8 | YPL102470 | 1.5D | SO | 247L (WINDOW LIFT) | C0242 |
| 10 | YPL102470 | 1.5D | RG | 247L (WINDOW LIFT) | C0321 |
| 11 | YPF100790 | 4.0D | WO | 139L (LHD VEHICLES) | C0099L |
| 12 | YPL102460 | 1.0D | PG | 139L (LHD VEHICLES) | C0089 |
| 14 | YPL102460 | 0.5D | WO | 769L (RADIO) | C0098 |
| 16 | YPL102470 | 2.5D | O | 139L (LHD VEHICLES) | C0056L |
| 17 | YPF100730 | 2.5D | NK | 139L (LHD VEHICLES) | C3766 |
| 18 | YPL102460 | 0.5D | PN | 769L (RADIO) | S/JOINT SJ58 |
| 20 | YPL102460 | 1.0D | PN | 139L (LHD VEHICLES) | S/JOINT SJ77A |

### C0582R — Junction box-Central

- **Location:** Behind RH side of Instrument panel — RHD condition illustrated
- **Housing part no.:** YQE102850 | **Colour:** BLACK | **Cavities:** 20WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 3 | YPF100750 | 4.0D | NS | 247R (WINDOW LIFT) | S/JOINT SJ15 |
| 4 | YPL102460 | 1.0D | LGW | 766R (COLD CLIMATE PACK) | C0249 |
| 6 | YPL102460 | 1.0D | LGW | 766R (COLD CLIMATE PACK) | C0250 |
| 8 | YPL102470 | 1.5D | SO | 247R (WINDOW LIFT) | C0242 |
| 10 | YPL102470 | 1.5D | RG | 247R (WINDOW LIFT) | C0321 |
| 11 | YPF100790 | 4.0D | WO | 200R (RHD VEHICLES) | C0099R |
| 12 | YPL102460 | 1.0D | PG | 200R (RHD VEHICLES) | C0089 |
| 14 | YPL102460 | 0.5D | WO | 769R (RADIO) | C0098 |
| 16 | YPL102470 | 2.5D | O | 200R (RHD VEHICLES) | C0056R |
| 17 | YPF100730 | 2.5D | NK | 200R (RHD VEHICLES) | C3766 |
| 18 | YPL102460 | 0.5D | PN | 769R (RADIO) | S/JOINT SJ58 |
| 20 | YPL102460 | 1.0D | PN | 200R (RHD VEHICLES) | S/JOINT SJ126 |

### C0615 — Switch-Luggage compartment-Tail door

- **Location:** Base of 'D' post RH side
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5D | PU | 902 (90 CWS) | C0259 |

### C0617 — Motor-Lock-Tail door

- **Location:** Center of taildoor, behind trim panel
- **Housing part no.:** YPC500140 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** TAILDOOR HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL000080 | 0.5D | O | 767 (CENTRAL DOOR LOCKING) | C1988 |
| 2 | YPL000080 | 0.5D | K | 767 (CENTRAL DOOR LOCKING) | C1988 |

### C0632 — Junction box-Battery

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPG800580 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** BATTERY TO FUSEBOX HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 10.0D | N | 499 (LEGACY ALL CCT) | C0192 |

### C0666 — Sounder-Battery backed

- **Location:** Behind LH headlamp
- **Housing part no.:** YPC108930 | **Colour:** BROWN | **Cavities:** 4WY
- **Harness:** WING LH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ALU1033 | 0.5D | B | 828 (BBUS) | C1265 |
| 2 | AFU3415 | 1.0D | B | 828 (BBUS) | C1265 |
| 3 | ALU1033 | 0.5D | B | 828 (BBUS) | C1265 |
| 4 | AFU3415 | 1.0D | B | 828 (BBUS) | CTAP |

### C0667L — Switch-Clutch pedal

- **Location:** Rear LH side of engine compartment — LHD condition illustrated
- **Housing part no.:** YPC107790 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPF10017 | 0.5D | BW | 254L (ENGINE MANAGEMENT DIESEL) | C0872 |
| 2 | YPF10017 | 0.5D | B | 139L (LHD VEHICLES) | S/JOINT SJ18 |

### C0667R — Switch-Clutch pedal

- **Location:** Rear RH side of engine compartment — RHD condition illustrated
- **Housing part no.:** YPC107790 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPF10017 | 0.5D | BW | 254R (ENGINE MANAGEMENT DIESEL) | C0872 |
| 2 | YPF10017 | 0.5D | B | 200R (RHD VEHICLES) | S/JOINT SJ19 |

### C0685 — Switch-Transmision-High-Low

- **Location:** Top of transfer box
- **Housing part no.:** YPC10181 | **Colour:** LIGHT GREY | **Cavities:** 3WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | DBP8548 | 0.5D | WB | 139L (LHD VEHICLES) | C1040L |
| 1 | DBP8548 | 0.5D | WB | 200R (RHD VEHICLES) | C1040R |
| 3 | DBP8548 | 0.5D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ13 |

### C0704 — Chassis harness to tail door harness

- **Location:** Base of 'D' post RH side
- **Housing part no.:** AFU3563 | **Colour:** NATURAL | **Cavities:** 6WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10027 | 1.5D | WB | 771 (110 PUMA ENGINE) | C1759 |
| 1 | YPL10027 | 1.5D | WB | 770 (90 PUMA ENGINE) | C0390 |
| 2 | YPL10027 | 1.5D | GP | 771 (110 PUMA ENGINE) | S/JOINT SJ20 |
| 2 | YPL10027 | 1.5D | GP | 770 (90 PUMA ENGINE) | S/JOINT SJ14 |
| 3 | DBP8548 | 0.75D | BG | 771 (110 PUMA ENGINE) | C1759 |
| 3 | DBP8548 | 0.75D | BG | 770 (90 PUMA ENGINE) | C0390 |
| 4 | DBP8548 | 1.0D | WG | 771 (110 PUMA ENGINE) | C1759 |
| 4 | DBP8548 | 1.0D | WG | 770 (90 PUMA ENGINE) | C0390 |
| 6 | YPL10027 | 1.5D | B | 771 (110 PUMA ENGINE) | S/JOINT SJ3 |
| 6 | YPL10027 | 1.5D | B | 770 (90 PUMA ENGINE) | S/JOINT SJ2 |

### C0718 — Trailer harness to chassis harness

- **Location:** Below RH rear wheelarch
- **Housing part no.:** YPC114860 | **Colour:** DARK GREY | **Cavities:** 9WY
- **Harness:** TOWING HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ100890 | 1.5D | GR | 499 (LEGACY ALL CCT) | C0499 |
| 2 | YPJ100890 | 2.0D | RB | 499 (LEGACY ALL CCT) | C0499 |
| 3 | YPJ100890 | 1.5D | GW | 499 (LEGACY ALL CCT) | C0499 |
| 4 | YPJ100890 | 1.5D | RO | 499 (LEGACY ALL CCT) | C0499 |
| 5 | YPJ100890 | 1.5D | GP | 499 (LEGACY ALL CCT) | C0499 |
| 6 | YPJ100540 | 2.0D | P | 499 (LEGACY ALL CCT) | C0596 |
| 7 | YPJ100890 | 1.5D | GN | 499 (LEGACY ALL CCT) | C0595 |
| 8 | YPJ100890 | 1.5D | RY | 499 (LEGACY ALL CCT) | C0439 |
| 9 | YPJ100540 | 2.0D | B | 499 (LEGACY ALL CCT) | C0499 |

### C0719 — Sensor-Ultrasonic

- **Location:** Behind headlining top of RH 'B' post
- **Housing part no.:** YPC10199 | **Colour:** BLACK | **Cavities:** 4WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3317 | 0.5D | BN | 900 (ULTRASONIC0 TRUCK-CB) | C0259 |
| 2 | AFU3317 | 0.5D | B | 900 (ULTRASONIC0 TRUCK-CB) | C0259 |
| 3 | AFU3317 | 0.5D | WB | 900 (ULTRASONIC0 TRUCK-CB) | C0259 |

### C0731L — Relay-Sounder-Alarm

- **Location:** Behind LH side of Instrument panel — LHD condition illustrated
- **Housing part no.:** YPP10004 | **Colour:** BROWN | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 30 | AFU3120 | 1.0D | OB | 22L (ANTI-THEFT ALARM) | C1264L |
| 85 | AFU3120 | 1.5D | PN | 22L (ANTI-THEFT ALARM) | S/JOINT SJ40 |
| 86 | AFU3119 | 0.5D | OW | 22L (ANTI-THEFT ALARM) | C0286 |
| 87A | AFU3120 | 1.0D | OR | 22L (ANTI-THEFT ALARM) | C0581L |
| 87 | AFU3120 | 1.5D | PN | 22L (ANTI-THEFT ALARM) | S/JOINT SJ40 |

### C0731R — Relay-Sounder-Alarm

- **Location:** Behind RH side of Instrument panel — RHD condition illustrated
- **Housing part no.:** YPP10004 | **Colour:** BROWN | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 30 | AFU3120 | 1.0D | OB | 22R (ANTI-THEFT ALARM) | C1264R |
| 85 | AFU3120 | 1.5D | PN | 22R (ANTI-THEFT ALARM) | S/JOINT SJ65 |
| 86 | AFU3119 | 0.5D | OW | 22R (ANTI-THEFT ALARM) | C0286 |
| 87A | AFU3120 | 1.0D | OR | 22R (ANTI-THEFT ALARM) | C0581R |
| 87 | AFU3120 | 1.5D | PN | 22R (ANTI-THEFT ALARM) | S/JOINT SJ65 |

### C0751 — Seat link harness to main harness

- **Location:** Beneath LH Front seat
- **Housing part no.:** YPC116820 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** SEAT LINK HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101510 | 0.75D | US | 56 (STARTING & CHARGING K1.8) | C0237 |
| 2 | YPL101510 | 0.75D | B | 56 (STARTING & CHARGING K1.8) | C0237 |

### C0787 — Sensor-Position-Accelerator pedal

- **Location:** Beneath footwell carpet - RH side
- **Housing part no.:** YPC111870 | **Colour:** BLACK | **Cavities:** 10WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| B | YPL10111 | 0.5D | PN | 254R (ENGINE MANAGEMENT DIESEL) | C0872 |
| D | YPL10111 | 0.5D | WG | 254R (ENGINE MANAGEMENT DIESEL) | C0872 |
| F | YPL10111 | 0.5D | RG | 254R (ENGINE MANAGEMENT DIESEL) | C0872 |
| K | YPL10111 | 0.5D | WS | 254R (ENGINE MANAGEMENT DIESEL) | C0872 |
| G | YPL10111 | 0.5D | B | 254R (ENGINE MANAGEMENT DIESEL) | C0872 |
| J | YPL10064 | 0.75D | B | 254R (ENGINE MANAGEMENT DIESEL) | C0872 |

### C0807 — Ground point

- **Location:** Rear RH side of engine compartment
- **Housing part no.:** YPG800660 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 1.0D | B | 768R (ALARM/CENTRAL DOOR LOCKING) | C0057R |
| 1 | - | 1.0D | B | 768L (ALARM/CENTRAL DOOR LOCKING) | C0057L |

### C0809 — Ground point

- **Location:** Rear RH side of engine compartment
- **Housing part no.:** YPG800220 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 4.0D | B | 9 (ABS LH) | C0501L |
| 1 | - | 4.0D | B | 10 (ABS RH) | C0501R |

### C0823 — Starter motor

- **Location:** Lower rear of engine - LH side
- **Housing part no.:** YPG801000 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** BATTERY TO STARTER MOTOR HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 50.0D | R | 499 (LEGACY ALL CCT) | C1641 |

### C0832 — Lamp-High mounted stop

- **Location:** Rear screen - lower
- **Housing part no.:** AFU4521 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** TAILDOOR HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AGU1318 | 1.0D | GP | 121 (HIGH MOUNTED STOP) | C1102 |

### C0837 — Turn signal indicator/ hazard flasher lamp-Rear-RH

- **Location:** RH rear of vehicle
- **Housing part no.:** YPC10070 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 1.5D | B | 770 (90 PUMA ENGINE) | S/JOINT SJ2 |
| 1 | AFU3802 | 1.5D | B | 771 (110 PUMA ENGINE) | S/JOINT SJ3 |
| 2 | AFU3802 | 1.5D | GW | 771 (110 PUMA ENGINE) | S/JOINT SJ17 |
| 2 | AFU3802 | 1.5D | GW | 770 (90 PUMA ENGINE) | S/JOINT SJ11 |

### C0872 — Engine control-module (ECM)

- **Location:** Rear RH side of engine compartment
- **Housing part no.:** YPC804160 | **Colour:** BLACK | **Cavities:** 53WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 2 | YPL802000 | 0.75D | B | 499 (LEGACY ALL CCT) | C0556 |
| 3 | YPL802000 | 0.75D | B | 499 (LEGACY ALL CCT) | C0559 |
| 5 | YPL802010 | 1.5D | N | 499 (LEGACY ALL CCT) | S/JOINT SJ30 |
| 7 | YPL104080 | 0.75D | B | 499 (LEGACY ALL CCT) | C1947 |
| 9 | YPL104080 | 0.5D | RB | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ71 |
| 10 | YPL104080 | 0.5D | UB | 10 (ABS RH) | S/JOINT SJ74 |
| 10 | YPL104080 | 0.5D | UB | 9 (ABS LH) | S/JOINT SJ73 |
| 10 | YPL104080 | 0.5D | UB | 151L (NO ABS) | S/JOINT SJ6 |
| 10 | YPL104080 | 0.5D | UB | 151R (NO ABS) | S/JOINT SJ9 |
| 11 | YPL104080 | 0.5D | GB | 10 (ABS RH) | S/JOINT SJ75 |
| 11 | YPL104080 | 0.5D | GB | 9 (ABS LH) | S/JOINT SJ72 |
| 11 | YPL104080 | 0.5D | GB | 151L (NO ABS) | S/JOINT SJ5 |
| 11 | YPL104080 | 0.5D | GB | 151R (NO ABS) | S/JOINT SJ10 |
| 12 | YPL104080 | 0.5D | BR | 200R (RHD VEHICLES) | C0029R |
| 12 | YPL104080 | 0.5D | BR | 139L (LHD VEHICLES) | C0029L |
| 13 | YPL104080 | 0.5D | B | 254L (ENGINE MANAGEMENT DIESEL) | C1589 |
| 13 | YPL104080 | 0.5D | B | 254R (ENGINE MANAGEMENT DIESEL) | C0787 |
| 15 | YPL104080 | 0.75D | U | 254 (ENGINE MANAGEMENT DIESEL) | C3766 |
| 16 | YPL104080 | 0.5D | LGS | 254R (ENGINE MANAGEMENT DIESEL) | C0061R |
| 16 | YPL104080 | 0.5D | LGS | 254L (ENGINE MANAGEMENT DIESEL) | C0061L |
| 17 | YPL801980 | 1.5D | N | 499 (LEGACY ALL CCT) | S/JOINT SJ30 |
| 19 | YPL104080 | 0.5D | WS | 254L (ENGINE MANAGEMENT DIESEL) | C1589 |
| 19 | YPL104080 | 0.5D | WS | 254R (ENGINE MANAGEMENT DIESEL) | C0787 |
| 20 | YPL104080 | 0.5D | RG | 254L (ENGINE MANAGEMENT DIESEL) | C1589 |
| 20 | YPL104080 | 0.5D | RG | 254R (ENGINE MANAGEMENT DIESEL) | C0787 |
| 21 | YPL104080 | 0.5D | BW | 254R (ENGINE MANAGEMENT DIESEL) | C0667R |
| 21 | YPL104080 | 0.5D | BW | 254L (ENGINE MANAGEMENT DIESEL) | C0667L |
| 22 | YPL104080 | 0.75D | B | 254L (ENGINE MANAGEMENT DIESEL) | C1589 |
| 22 | YPL104080 | 0.75D | B | 254R (ENGINE MANAGEMENT DIESEL) | C0787 |
| 23 | YPL104080 | 0.75D | B | 14 (AIRCON) | C3690 |
| 25 | YPL104080 | 0.75D | BO | 499 (LEGACY ALL CCT) | C3766 |
| 29 | YPL801980 | 1.5D | N | 499 (LEGACY ALL CCT) | S/JOINT SJ30 |
| 32 | YPL104080 | 0.75D | U | 14 (AIRCON) | C3690 |
| 33 | YPL104080 | 0.75D | BS | 14 (AIRCON) | C1671 |
| 38 | YPL104080 | 0.5D | PN | 254L (ENGINE MANAGEMENT DIESEL) | C1589 |
| 38 | YPL104080 | 0.5D | PN | 254R (ENGINE MANAGEMENT DIESEL) | C0787 |
| 39 | YPL104080 | 0.5D | RG | 499 (LEGACY ALL CCT) | S/JOINT SJ70 |
| 40 | YPL104080 | 0.75D | NP | 254 (ENGINE MANAGEMENT DIESEL) | C0190 |
| 42 | YPL801990 | 0.75D | B | 499 (LEGACY ALL CCT) | C0556 |
| 44 | YPL104080 | 0.5D | WG | 254L (ENGINE MANAGEMENT DIESEL) | C1589 |
| 44 | YPL104080 | 0.5D | WG | 254R (ENGINE MANAGEMENT DIESEL) | C0787 |
| 45 | YPL104080 | 0.75D | G | 254 (ENGINE MANAGEMENT DIESEL) | C0190 |
| 46 | YPL104080 | 0.75D | GP | 499 (LEGACY ALL CCT) | C0288 |
| 48 | YPL104080 | 0.5D | UR | 499 (LEGACY ALL CCT) | C3766 |
| 49 | YPL104080 | 0.75D | PW | 14 (AIRCON) | C3766 |
| 50 | YPL104080 | 0.75D | R | 14 (AIRCON) | C3690 |
| 52 | YPL104080 | 0.5D | UB | 14 (AIRCON) | C3766 |
| 53 | YPL801990 | 0.75D | B | 499 (LEGACY ALL CCT) | C0559 |

### C0928 — Turn signal indicator/ hazard flasher lamp-Rear-LH

- **Location:** LH rear of vehicle
- **Housing part no.:** YPC10070 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 1.5D | B | 771 (110 PUMA ENGINE) | S/JOINT SJ28 |
| 1 | AFU3802 | 1.5D | B | 770 (90 PUMA ENGINE) | S/JOINT SJ27 |
| 2 | AFU3802 | 1.5D | GR | 771 (110 PUMA ENGINE) | S/JOINT SJ16 |
| 2 | AFU3802 | 1.5D | GR | 770 (90 PUMA ENGINE) | S/JOINT SJ10 |

### C0929 — Chassis harness to trailer harness

- **Location:** Below RH rear wheelarch
- **Housing part no.:** YPC114850 | **Colour:** GREY | **Cavities:** 9WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101830 | 1.5D | GR | 771 (110 PUMA ENGINE) | S/JOINT SJ16 |
| 1 | YPL101830 | 1.5D | GR | 770 (90 PUMA ENGINE) | S/JOINT SJ10 |
| 2 | YPL101840 | 0.75D | RB | 771 (110 PUMA ENGINE) | S/JOINT SJ18 |
| 2 | YPL101840 | 0.75D | RB | 770 (90 PUMA ENGINE) | S/JOINT SJ12 |
| 3 | YPL101830 | 1.5D | GW | 771 (110 PUMA ENGINE) | S/JOINT SJ17 |
| 3 | YPL101830 | 1.5D | GW | 770 (90 PUMA ENGINE) | S/JOINT SJ11 |
| 4 | YPL101840 | 0.75D | RO | 771 (110 PUMA ENGINE) | S/JOINT SJ15 |
| 4 | YPL101840 | 0.75D | RO | 770 (90 PUMA ENGINE) | S/JOINT SJ9 |
| 5 | YPL101830 | 1.5D | GP | 771 (110 PUMA ENGINE) | S/JOINT SJ20 |
| 5 | YPL101830 | 1.5D | GP | 770 (90 PUMA ENGINE) | S/JOINT SJ14 |
| 6 | YPL101700 | 2.5D | P | 771 (110 PUMA ENGINE) | C1759 |
| 6 | YPL101700 | 2.5D | P | 770 (90 PUMA ENGINE) | C0390 |
| 7 | YPL101830 | 1.5D | GN | 771 (110 PUMA ENGINE) | C1759 |
| 7 | YPL101830 | 1.5D | GN | 770 (90 PUMA ENGINE) | C0390 |
| 8 | YPL101830 | 1.5D | RY | 771 (110 PUMA ENGINE) | C1759 |
| 8 | YPL101830 | 1.5D | RY | 770 (90 PUMA ENGINE) | C0390 |
| 9 | YPL101700 | 2.5D | B | 771 (110 PUMA ENGINE) | S/JOINT SJ3 |
| 9 | YPL101700 | 2.5D | B | 770 (90 PUMA ENGINE) | S/JOINT SJ2 |

### C0994L — Relay-Heated front-screen

- **Location:** Behind LH side of Instrument panel — LHD condition illustrated
- **Housing part no.:** AFU3271 | **Colour:** YELLOW | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 30 | YPL10045 | 2.5D | NP | 766L (COLD CLIMATE PACK) | C3764 |
| 85 | AFU3119 | 0.5D | PY | 109L (HEATED FRONT SCREEN) | C1624L |
| 86 | AFU3119 | 0.5D | B | 766L (COLD CLIMATE PACK) | C0289 |
| 87 | YPL10045 | 2.5D | PS | 766L (COLD CLIMATE PACK) | S/JOINT SJ42 |

### C0994R — Relay-Heated front-screen

- **Location:** Behind RH side of Instrument panel — RHD condition illustrated
- **Housing part no.:** AFU3271 | **Colour:** YELLOW | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 30 | YPL10045 | 2.5D | NP | 766R (COLD CLIMATE PACK) | C3764 |
| 85 | AFU3119 | 0.5D | PY | 109R (HEATED FRONT SCREEN) | C1624R |
| 86 | AFU3119 | 0.5D | B | 766R (COLD CLIMATE PACK) | C0289 |
| 87 | YPL10045 | 2.5D | PS | 766R (COLD CLIMATE PACK) | S/JOINT SJ42 |

<!-- connector group C1xx -->

### C1040L — Instrument cluster

- **Location:** Behind instrument cluster
- **Housing part no.:** YPC901800 | **Colour:** BLACK | **Cavities:** 32WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101310 | 0.5D | PN | 139L (LHD VEHICLES) | C0287 |
| 2 | YPL101310 | 0.5D | WG | 139L (LHD VEHICLES) | C0285 |
| 5 | YPL101310 | 0.5D | BW | 9 (ABS LH) | C0501L |
| 8 | YPL101910 | 0.75D | YP | 139L (LHD VEHICLES) | C0376 |
| 11 | YPL101310 | 0.5D | RS | 9 (ABS LH) | C0501L |
| 12 | YPL101310 | 0.5D | BW | 139L (LHD VEHICLES) | C0288 |
| 13 | YPL101310 | 0.5D | BR | 139L (LHD VEHICLES) | C0195 |
| 14 | YPL101310 | 0.5D | WN | 109L (HEATED FRONT SCREEN) | C1624L |
| 15 | YPL101310 | 0.5D | YS | 9 (ABS LH) | C0501L |
| 16 | YPL101310 | 0.5D | UB | 139L (LHD VEHICLES) | S/JOINT SJ6 |
| 17 | YPL101310 | 0.5D | B | 139L (LHD VEHICLES) | C0288 |
| 18 | YPL101310 | 0.5D | WP | 139L (LHD VEHICLES) | C0100 |
| 19 | YPL101310 | 0.5D | WB | 139L (LHD VEHICLES) | C0285 |
| 20 | YPL101310 | 0.5D | RY | 139L (LHD VEHICLES) | S/JOINT SJ47 |
| 21 | YPL101310 | 0.5D | BR | 139L (LHD VEHICLES) | C0096 |
| 22 | YPL101310 | 0.5D | GR | 139L (LHD VEHICLES) | C0287 |
| 23 | YPL101310 | 0.5D | GW | 139L (LHD VEHICLES) | C0287 |
| 24 | YPL101310 | 0.5D | LGP | 139L (LHD VEHICLES) | C0536L |
| 25 | YPL101310 | 0.5D | RB | 139L (LHD VEHICLES) | C0288 |
| 26 | YPL101310 | 0.5D | GN | 139L (LHD VEHICLES) | S/JOINT SJ49 |
| 27 | YPL101310 | 0.5D | US | 139L (LHD VEHICLES) | S/JOINT SJ41 |
| 28 | YPL101310 | 0.5D | WB | 139L (LHD VEHICLES) | C0685 |
| 29 | YPL101310 | 0.5D | BU | 151L (NO ABS) | C0306 |
| 29 | YPL101310 | 0.5D | BU | 9 (ABS LH) | S/JOINT SJ37 |
| 30 | YPL101310 | 0.5D | K | 22L (ANTI-THEFT ALARM) | C0057L |
| 31 | YPL101910 | 0.75D | GO | 139L (LHD VEHICLES) | C0376 |
| 32 | YPL101310 | 0.5D | GB | 139L (LHD VEHICLES) | S/JOINT SJ5 |

### C1040R — Instrument cluster

- **Location:** Behind instrument cluster
- **Housing part no.:** YPC901800 | **Colour:** BLACK | **Cavities:** 32WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101310 | 0.5D | PN | 200R (RHD VEHICLES) | C0287 |
| 2 | YPL101310 | 0.5D | WG | 200R (RHD VEHICLES) | C0285 |
| 5 | YPL101310 | 0.5D | BW | 10 (ABS RH) | C0501R |
| 8 | YPL101910 | 0.75D | YP | 200R (RHD VEHICLES) | C0376 |
| 11 | YPL101310 | 0.5D | RS | 10 (ABS RH) | C0501R |
| 12 | YPL101310 | 0.5D | BW | 200R (RHD VEHICLES) | C0288 |
| 13 | YPL101310 | 0.5D | BR | 200R (RHD VEHICLES) | C0195 |
| 14 | YPL101310 | 0.5D | WN | 109R (HEATED FRONT SCREEN) | C1624R |
| 15 | YPL101310 | 0.5D | YS | 10 (ABS RH) | C0501R |
| 16 | YPL101310 | 0.5D | UB | 200R (RHD VEHICLES) | S/JOINT SJ9 |
| 17 | YPL101310 | 0.5D | B | 200R (RHD VEHICLES) | C0288 |
| 19 | YPL101310 | 0.5D | WB | 200R (RHD VEHICLES) | C0285 |
| 20 | YPL101310 | 0.5D | RY | 200R (RHD VEHICLES) | S/JOINT SJ47 |
| 21 | YPL101310 | 0.5D | BR | 200R (RHD VEHICLES) | C0096 |
| 22 | YPL101310 | 0.5D | GR | 200R (RHD VEHICLES) | C0287 |
| 23 | YPL101310 | 0.5D | GW | 200R (RHD VEHICLES) | C0287 |
| 24 | YPL101310 | 0.5D | LGP | 200R (RHD VEHICLES) | C0536R |
| 25 | YPL101310 | 0.5D | RB | 200R (RHD VEHICLES) | C0288 |
| 26 | YPL101310 | 0.5D | GN | 200R (RHD VEHICLES) | S/JOINT SJ49 |
| 27 | YPL101310 | 0.5D | UO | 200R (RHD VEHICLES) | S/JOINT SJ64 |
| 28 | YPL101310 | 0.5D | WB | 200R (RHD VEHICLES) | C0685 |
| 29 | YPL101310 | 0.5D | BU | 151R (NO ABS) | C0306 |
| 29 | YPL101310 | 0.5D | BU | 10 (ABS RH) | S/JOINT SJ53 |
| 30 | YPL101310 | 0.5D | K | 22R (ANTI-THEFT ALARM) | C0057R |
| 31 | YPL101910 | 0.75D | GO | 200R (RHD VEHICLES) | C0376 |
| 32 | YPL101310 | 0.5D | GB | 200R (RHD VEHICLES) | S/JOINT SJ10 |

### C1042 — Switch-Column

- **Location:** Underside of steering column
- **Housing part no.:** AFU3574 | **Colour:** NATURAL | **Cavities:** 8WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10002 | 2.0D | U | 200R (RHD VEHICLES) | S/JOINT SJ61 |
| 2 | AFU3572 | 0.5D | GW | 200R (RHD VEHICLES) | C0287 |
| 3 | YPL10002 | 1.5D | LGN | 200R (RHD VEHICLES) | S/JOINT SJ44 |
| 4 | AFU3572 | 0.5D | GR | 200R (RHD VEHICLES) | C0287 |
| 5 | YPL10002 | 2.0D | UW | 200R (RHD VEHICLES) | C0581R |
| 6 | YPL10002 | 1.5D | UR | 200R (RHD VEHICLES) | C0581R |
| 7 | YPL10002 | 1.5D | NP | 200R (RHD VEHICLES) | C0580R |
| 8 | YPL10002 | 1.5D | PB | 200R (RHD VEHICLES) | C0287 |

### C1082 — Lighting control switch

- **Location:** Underside of steering column
- **Housing part no.:** AFU3855 | **Colour:** NATURAL | **Cavities:** 4WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3725 | 2.5D | NU | 139L (LHD VEHICLES) | C3764 |
| 2 | AFU3567 | 1.5D | R | 139L (LHD VEHICLES) | C0581L |
| 4 | AFU3725 | 2.5D | U | 139L (LHD VEHICLES) | C3764 |

### C1102 — Tail door harness to chassis harness

- **Location:** Base of 'D' post RH side
- **Housing part no.:** AFU3585 | **Colour:** NATURAL | **Cavities:** 6WY
- **Harness:** TAILDOOR HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ10008 | 1.5D | WB | 111 (HEATED REAR SCREEN) | C0381 |
| 2 | DBP8550 | 1.0D | GP | 121 (HIGH MOUNTED STOP) | C0832 |
| 3 | DBP8550 | 1.0D | BG | 193 (WIPERS & WASHERS REAR) | C0124 |
| 4 | DBP8550 | 1.0D | WG | 193 (WIPERS & WASHERS REAR) | S/JOINT SJ2 |
| 6 | YPJ10008 | 1.5D | B | 193 (WIPERS & WASHERS REAR) | S/JOINT SJ1 |
| 6 | DBP8550 | 1.0D | B | 1053 (HEATED REAR SCREEN NO REAR WASH WIPE) | C0382 |

### C1105 — Switch-Park-Rear wiper

- **Location:** Center of taildoor, behind trim panel
- **Housing part no.:** YPC10068 | **Colour:** BLACK | **Cavities:** 3WY
- **Harness:** TAILDOOR HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 1.0D | NLG | 193 (WIPERS & WASHERS REAR) | C0124 |
| 2 | AFU3802 | 1.0D | WG | 193 (WIPERS & WASHERS REAR) | S/JOINT SJ2 |
| 3 | AFU3802 | 1.5D | B | 193 (WIPERS & WASHERS REAR) | S/JOINT SJ1 |

### C1136 — Aerial

- **Location:** Behind RH side of Instrument panel — RHD condition illustrated
- **Housing part no.:** ASSYEND | **Colour:** NO COLOUR | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ASSEMBLY | 0.5D | W | 22L (ANTI-THEFT ALARM) | C0061L |
| 1 | ASSEMBLY | 0.5D | W | 22R (ANTI-THEFT ALARM) | C0061R |

### C1209 — Lamp-Interior-Rear

- **Location:** Rear of headlining
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5D | B | 903 (110 CWS) | C0259 |

### C1210 — Lamp-Interior-Front

- **Location:** Front of headlining in the center
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5D | B | 902 (90 CWS) | CTAP |
| 1 | AFU3262 | 0.5D | B | 903 (110 CWS) | CTAP |
| 1 | AFU3262 | 0.5D | B | 904 (INTERIOR LAMPS FRONT) | C0259 |

### C1264L — Main harness to LH fender harness

- **Location:** Rear LH side of engine compartment — LHD condition illustrated
- **Housing part no.:** YPC10549 | **Colour:** GREY | **Cavities:** 14WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | DBP8548 | 0.5D | US | 139L (LHD VEHICLES) | S/JOINT SJ41 |
| 2 | YPL10027 | 1.5D | UK | 139L (LHD VEHICLES) | C0581L |
| 3 | YPL10027 | 2.0D | B | 139L (LHD VEHICLES) | C0550 |
| 4 | DBP8548 | 0.5D | GR | 139L (LHD VEHICLES) | C0287 |
| 5 | DBP8548 | 0.5D | RB | 139L (LHD VEHICLES) | C0288 |
| 6 | DBP8548 | 0.75D | PB | 139L (LHD VEHICLES) | C0287 |
| 7 | DBP8548 | 1.0D | RO | 107L (HEADLAMP LEVEL (MANUAL)) | C0286 |
| 8 | DBP8548 | 1.0D | OB | 22L (ANTI-THEFT ALARM) | C0731L |
| 9 | DBP8548 | 1.0D | B | 22L (ANTI-THEFT ALARM) | S/JOINT SJ36 |
| 10 | DBP8548 | 0.5D | B | 22L (ANTI-THEFT ALARM) | C0285 |
| 11 | DBP8548 | 0.5D | B | 22L (ANTI-THEFT ALARM) | C0286 |
| 12 | YPL10027 | 1.5D | LGB | 139L (LHD VEHICLES) | C0285 |
| 13 | DBP8548 | 0.5D | BLG | 139L (LHD VEHICLES) | C0073 |
| 14 | DBP8548 | 1.0D | UY | 107L (HEADLAMP LEVEL (MANUAL)) | S/JOINT SJ56 |

### C1264R — Main harness to LH fender harness

- **Location:** Rear LH side of engine compartment — RHD condition illustrated
- **Housing part no.:** YPC10549 | **Colour:** GREY | **Cavities:** 14WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10027 | 1.5D | US | 200R (RHD VEHICLES) | C0581R |
| 2 | YPL10027 | 1.5D | UK | 200R (RHD VEHICLES) | C0581R |
| 3 | YPL10027 | 2.0D | B | 200R (RHD VEHICLES) | C0550 |
| 4 | DBP8548 | 0.5D | GR | 200R (RHD VEHICLES) | C0287 |
| 5 | DBP8548 | 0.5D | RB | 200R (RHD VEHICLES) | C0288 |
| 6 | DBP8548 | 0.75D | PB | 200R (RHD VEHICLES) | C0287 |
| 7 | DBP8548 | 1.0D | RO | 107R (HEADLAMP LEVEL (MANUAL)) | C0286 |
| 8 | DBP8548 | 1.0D | OB | 22R (ANTI-THEFT ALARM) | C0731R |
| 9 | DBP8548 | 1.0D | B | 22R (ANTI-THEFT ALARM) | S/JOINT SJ36 |
| 10 | DBP8548 | 0.5D | B | 22R (ANTI-THEFT ALARM) | C0285 |
| 11 | DBP8548 | 0.5D | B | 22R (ANTI-THEFT ALARM) | C0286 |
| 12 | YPL10027 | 1.5D | LGB | 200R (RHD VEHICLES) | C0285 |
| 13 | DBP8548 | 0.5D | BLG | 200R (RHD VEHICLES) | C0073 |
| 14 | DBP8548 | 1.0D | UY | 107R (HEADLAMP LEVEL (MANUAL)) | S/JOINT SJ56 |

### C1265 — LH fender harness to main harness

- **Location:** Rear LH side of engine compartment — LHD condition illustrated
- **Housing part no.:** YPC10469 | **Colour:** GREY | **Cavities:** 14WY
- **Harness:** WING LH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ10008 | 1.5D | US | 499 (LEGACY ALL CCT) | C0009 |
| 2 | YPJ10008 | 1.5D | UK | 499 (LEGACY ALL CCT) | C0009 |
| 3 | YPJ10008 | 1.5D | B | 499 (LEGACY ALL CCT) | C0009 |
| 4 | DBP8550 | 0.75D | GR | 499 (LEGACY ALL CCT) | C0001 |
| 5 | DBP8550 | 0.5D | RB | 499 (LEGACY ALL CCT) | C0538 |
| 6 | DBP8550 | 0.75D | PB | 896 (BASIC) | C0003 |
| 6 | DBP8550 | 0.75D | PB | 897 (MILITARY) | C1913 |
| 7 | DBP8550 | 1.0D | UO | 898 (B.O. CIVILIAN) | C1007 |
| 7 | DBP8550 | 0.5D | RO | 107 (HEADLAMP LEVEL (MANUAL)) | C0071 |
| 7 | DBP8550 | 1.0D | UO | 897 (MILITARY) | C1007 |
| 8 | DBP8550 | 1.0D | OB | 295 (ALARM SOUNDER) | C0520 |
| 9 | DBP8550 | 1.0D | B | 828 (BBUS) | C0666 |
| 10 | DBP8550 | 0.5D | B | 828 (BBUS) | C0666 |
| 11 | DBP8550 | 0.5D | B | 828 (BBUS) | C0666 |
| 12 | DBP8550 | 0.5D | LGB | 499 (LEGACY ALL CCT) | C0008 |
| 13 | DBP8550 | 0.5D | BLG | 499 (LEGACY ALL CCT) | C0021 |
| 14 | DBP8550 | 0.5D | UY | 107 (HEADLAMP LEVEL (MANUAL)) | C0071 |

### C1266 — Main harness to RH fender harness

- **Location:** Rear RH side of engine compartment — RHD condition illustrated
- **Housing part no.:** YPC10633 | **Colour:** GREY | **Cavities:** 10WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10027 | 1.5D | UO | 139L (LHD VEHICLES) | C0581L |
| 1 | YPL10027 | 1.5D | UO | 200R (RHD VEHICLES) | S/JOINT SJ64 |
| 2 | YPL10027 | 1.5D | UB | 139L (LHD VEHICLES) | C0581L |
| 2 | YPL10027 | 1.5D | UB | 200R (RHD VEHICLES) | C0581R |
| 3 | YPL10027 | 1.5D | B | 499 (LEGACY ALL CCT) | C0550 |
| 4 | DBP8548 | 0.5D | GW | 499 (LEGACY ALL CCT) | C0287 |
| 5 | DBP8548 | 1.0D | RO | 499 (LEGACY ALL CCT) | S/JOINT SJ50 |
| 6 | DBP8548 | 0.75D | PB | 499 (LEGACY ALL CCT) | C0287 |
| 7 | DBP8548 | 1.0D | RO | 107 (HEADLAMP LEVEL (MANUAL)) | C0286 |
| 8 | DBP8548 | 1.0D | UY | 107 (HEADLAMP LEVEL (MANUAL)) | S/JOINT SJ56 |

### C1267 — RH fender harness to main harness

- **Location:** Rear RH side of engine compartment — RHD condition illustrated
- **Housing part no.:** YPC10468 | **Colour:** GREY | **Cavities:** 10WY
- **Harness:** WING RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ10008 | 1.5D | UO | 499 (LEGACY ALL CCT) | C0011 |
| 2 | YPJ10008 | 1.5D | UB | 499 (LEGACY ALL CCT) | C0011 |
| 3 | YPJ10008 | 1.5D | B | 107 (HEADLAMP LEVEL (MANUAL)) | C0011 |
| 3 | YPJ10008 | 1.5D | B | 896 (BASIC) | C0011 |
| 3 | YPJ10008 | 1.5D | B | 897 (MILITARY) | C0011 |
| 3 | YPJ10008 | 1.5D | B | 898 (B.O. CIVILIAN) | C0011 |
| 4 | DBP8550 | 0.75D | GW | 499 (LEGACY ALL CCT) | C0002 |
| 5 | DBP8550 | 0.5D | RO | 899 (CIVILIAN) | C0537 |
| 5 | DBP8550 | 0.5D | RB | 897 (MILITARY) | C0537 |
| 6 | DBP8550 | 0.75D | PB | 899 (CIVILIAN) | C0004 |
| 7 | DBP8550 | 0.5D | RO | 107 (HEADLAMP LEVEL (MANUAL)) | C0070 |
| 7 | DBP8550 | 1.0D | UO | 897 (MILITARY) | C1008 |
| 7 | DBP8550 | 1.0D | UO | 898 (B.O. CIVILIAN) | C1008 |
| 8 | DBP8550 | 0.5D | UY | 107 (HEADLAMP LEVEL (MANUAL)) | C0070 |
| 9 | YPJ10008 | 1.5D | NW | 765 (DIM/DIP) | C0014 |
| 10 | YPJ10008 | 1.5D | NG | 765 (DIM/DIP) | C0014 |

### C1305 — Chassis harness to trailer harness

- **Location:** Below RH rear wheelarch
- **Housing part no.:** YPC114850 | **Colour:** GREY | **Cavities:** 9WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101830 | 1.5D | GR | 772 (130 PUMA ENGINE) | S/JOINT SJ22 |
| 1 | YPL101830 | 1.5D | GR | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ7 |
| 2 | YPL101830 | 1.5D | RB | 772 (130 PUMA ENGINE) | S/JOINT SJ23 |
| 2 | YPL101830 | 1.5D | RB | 985 (110 PUMA ENGINE HCPU) | C0140 |
| 3 | YPL101830 | 1.5D | GW | 772 (130 PUMA ENGINE) | S/JOINT SJ25 |
| 3 | YPL101830 | 1.5D | GW | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ6 |
| 4 | YPL101830 | 1.5D | RO | 772 (130 PUMA ENGINE) | S/JOINT SJ24 |
| 4 | YPL101830 | 1.5D | RO | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ8 |
| 5 | YPL101830 | 1.5D | GP | 772 (130 PUMA ENGINE) | S/JOINT SJ21 |
| 5 | YPL101830 | 1.5D | GP | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ5 |
| 6 | YPL101700 | 2.5D | P | 772 (130 PUMA ENGINE) | C1763 |
| 6 | YPL101700 | 2.5D | P | 985 (110 PUMA ENGINE HCPU) | C1759 |
| 7 | YPL101830 | 1.5D | GN | 772 (130 PUMA ENGINE) | C1763 |
| 7 | YPL101830 | 1.5D | GN | 985 (110 PUMA ENGINE HCPU) | C1759 |
| 8 | YPL101830 | 1.5D | RY | 772 (130 PUMA ENGINE) | C1763 |
| 8 | YPL101830 | 1.5D | RY | 985 (110 PUMA ENGINE HCPU) | C1759 |
| 9 | YPL101700 | 2.0D | B | 772 (130 PUMA ENGINE) | S/JOINT SJ26 |
| 9 | YPL101700 | 2.0D | B | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ4 |

### C1398 — Ground point

- **Location:** Behind center of Instrument panel
- **Housing part no.:** YPG800220 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 1.0D | B | 22 (ANTI-THEFT ALARM) | C0488 |
| 1 | - | 1.5D | B | 499 (LEGACY ALL CCT) | C0288 |

### C1401 — Main harness to link harness

- **Location:** Beneath LH Front seat
- **Housing part no.:** YPC110710 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ100640 | 0.75D | US | 766 (COLD CLIMATE PACK) | C0250 |
| 2 | YPJ100620 | 0.5D | B | 766 (COLD CLIMATE PACK) | S/JOINT SJ12 |

### C1403 — Main harness to link harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC110710 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ100640 | 0.75D | UK | 766 (COLD CLIMATE PACK) | C0249 |
| 2 | YPJ100620 | 0.5D | B | 766 (COLD CLIMATE PACK) | S/JOINT SJ12 |

### C1412 — Ground point

- **Location:** RH side of transfer box
- **Housing part no.:** YPG900120 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 4.0D | B | 772 (130 PUMA ENGINE) | S/JOINT SJ1 |

### C1413 — Ground point

- **Location:** RH side of transfer box
- **Housing part no.:** YPG900110 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 4.0D | B | 772 (130 PUMA ENGINE) | S/JOINT SJ26 |

### C1492 — Front Speaker-LH

- **Location:** Instrument panel-left-lower
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ADU9566 | 0.5D | BN | 769 (RADIO) | C0092 |
| 1 | ADU9566 | 0.5D | BN | 769 (RADIO) | C0530 |

### C1510 — Main harness to front wash/wipe harness

- **Location:** Behind RH side of Instrument panel
- **Housing part no.:** YPC10018 | **Colour:** NATURAL | **Cavities:** 6WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ10006 | 2.0D | B | 139L (LHD VEHICLES) | C0289 |
| 2 | YPJ10006 | 2.0D | NLG | 139L (LHD VEHICLES) | C0303L |
| 3 | YPJ10006 | 2.0D | ULG | 139L (LHD VEHICLES) | C1740 |
| 4 | YPJ10006 | 2.0D | WG | 139L (LHD VEHICLES) | S/JOINT SJ45 |
| 5 | YPJ10006 | 2.0D | RLG | 139L (LHD VEHICLES) | C1740 |

### C1511 — Front wash/wipe harness to main harness

- **Location:** Behind RH side of Instrument panel
- **Housing part no.:** YPC10038 | **Colour:** NATURAL | **Cavities:** 6WY
- **Harness:** WIPER MOTOR LINK-LH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3560 | 1.0D | B | 499 (LEGACY ALL CCT) | C0030 |
| 2 | AFU3560 | 1.0D | NLG | 499 (LEGACY ALL CCT) | C0030 |
| 3 | AFU3560 | 1.0D | ULG | 499 (LEGACY ALL CCT) | C0030 |
| 4 | YPL10002 | 1.5D | WG | 499 (LEGACY ALL CCT) | C0030 |
| 5 | AFU3560 | 1.0D | RLG | 499 (LEGACY ALL CCT) | C0030 |

### C1558 — Sensor-Temperature and Manifold-Absolute Pressure (TMAP)

- **Location:** LH side of engine
- **Housing part no.:** YPC804080 | **Colour:** BLACK | **Cavities:** 4WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 0.5 | GP | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 2 | - | 0.5 | OB | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 3 | - | 0.5 | UG | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |

### C1559 — Sensor-Heated-oxygen (HO2S)

- **Location:** RH side of engine compartment
- **Housing part no.:** YPC910470 | **Colour:** BLACK | **Cavities:** 6WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL901740 | 0.5D | R | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |
| 2 | YPL901740 | 0.5D | Y | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |
| 3 | YPL901740 | 1.0D | W | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |
| 4 | YPL901740 | 1.0D | G | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ31 |
| 5 | YPL901740 | 0.5D | SU | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |
| 6 | YPL901740 | 0.5D | B | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |

### C1577 — Front Speaker-RH

- **Location:** Instrument panel-right-lower
- **Housing part no.:** AFU4521 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AGU1318 | 0.5D | BK | 769 (RADIO) | C0531 |
| 1 | AGU1318 | 0.5D | BK | 769 (RADIO) | C0092 |

### C1582 — Aerial

- **Location:** Behind LH side of Instrument panel — LHD condition illustrated
- **Housing part no.:** BAREEND | **Colour:** NO COLOUR | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | CUT_BARE_END | 0.5D | SCR | 22L (ANTI-THEFT ALARM) | C0061L |
| 1 | CUT_BARE_END | 0.5D | SCR | 22R (ANTI-THEFT ALARM) | C0061R |

### C1589 — Sensor-Position-Accelerator pedal

- **Location:** Beneath footwell carpet - LH side
- **Housing part no.:** YPC111870 | **Colour:** BLACK | **Cavities:** 10WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| B | YPL10111 | 0.5D | PN | 254L (ENGINE MANAGEMENT DIESEL) | C0872 |
| D | YPL10111 | 0.5D | WG | 254L (ENGINE MANAGEMENT DIESEL) | C0872 |
| F | YPL10111 | 0.5D | RG | 254L (ENGINE MANAGEMENT DIESEL) | C0872 |
| K | YPL10111 | 0.5D | WS | 254L (ENGINE MANAGEMENT DIESEL) | C0872 |
| G | YPL10111 | 0.5D | B | 254L (ENGINE MANAGEMENT DIESEL) | C0872 |
| J | YPL10064 | 0.75D | B | 254L (ENGINE MANAGEMENT DIESEL) | C0872 |

### C1624L — Unit-Timer-Heated-front screen

- **Location:** Behind LH side of Instrument panel — LHD condition illustrated
- **Housing part no.:** YPP10001 | **Colour:** BLACK | **Cavities:** 9WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 2 | AFU3228 | 0.5D | B | 766L (COLD CLIMATE PACK) | C0289 |
| 4 | AFU3228 | 0.5D | WG | 766L (COLD CLIMATE PACK) | C0285 |
| 5 | AFU3228 | 0.5D | KO | 109L (HEATED FRONT SCREEN) | C0131 |
| 6 | AFU3228 | 0.5D | WN | 109L (HEATED FRONT SCREEN) | C1040L |
| 8 | AFU3228 | 0.5D | PY | 109L (HEATED FRONT SCREEN) | C0994L |

### C1624R — Unit-Timer-Heated-front screen

- **Location:** Behind RH side of Instrument panel — RHD condition illustrated
- **Housing part no.:** YPP10001 | **Colour:** BLACK | **Cavities:** 9WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 2 | AFU3228 | 0.5D | B | 766R (COLD CLIMATE PACK) | C0289 |
| 4 | AFU3228 | 0.5D | WG | 766R (COLD CLIMATE PACK) | C0285 |
| 5 | AFU3228 | 0.5D | KO | 109R (HEATED FRONT SCREEN) | C0131 |
| 6 | AFU3228 | 0.5D | WN | 109R (HEATED FRONT SCREEN) | C1040R |
| 8 | AFU3228 | 0.5D | PY | 109R (HEATED FRONT SCREEN) | C0994R |

### C1641 — Battery

- **Location:** Beneath LH Front seat
- **Housing part no.:** YPG800200 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** BATTERY TO STARTER MOTOR HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 50.0D | R | 499 (LEGACY ALL CCT) | C0823 |

### C1656L — Sensor-Yaw Rate

- **Location:** Behind LH side of Instrument panel
- **Housing part no.:** YPC800590 | **Colour:** BLACK | **Cavities:** 4WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101500 | 0.5D | B | 9 (ABS LH) | S/JOINT SJ46 |
| 2 | YPL101500 | 0.5D | GB | 9 (ABS LH) | C0501L |
| 3 | YPL101500 | 0.5D | UB | 9 (ABS LH) | C0501L |
| 4 | YPL101500 | 0.5D | GO | 9 (ABS LH) | S/JOINT SJ34 |

### C1656R — Sensor-Yaw Rate

- **Location:** Behind LH side of Instrument panel
- **Housing part no.:** YPC800590 | **Colour:** BLACK | **Cavities:** 4WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101500 | 0.5D | B | 10 (ABS RH) | S/JOINT SJ66 |
| 2 | YPL101500 | 0.5D | GB | 10 (ABS RH) | C0501R |
| 3 | YPL101500 | 0.5D | UB | 10 (ABS RH) | C0501R |
| 4 | YPL101500 | 0.5D | GO | 10 (ABS RH) | S/JOINT SJ63 |

### C1661 — Ground point

- **Location:** Lower LH front of engine compartment
- **Housing part no.:** YPG900050 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** BATTERY NEGATIVE HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 50.0D | B | 499 (LEGACY ALL CCT) | C0045 |
| 1 | - | 50.0D | B | 499 (LEGACY ALL CCT) | C3307 |

### C1671 — Switch-Thermostatic

- **Location:** Behind center of Instrument panel
- **Housing part no.:** YPC113330 | **Colour:** YELLOW | **Cavities:** 3WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL102180 | 1.0D | B | 14 (AIRCON) | S/JOINT SJ14 |
| 2 | YPL102180 | 0.75D | BS | 14 (AIRCON) | C0872 |
| 3 | YPL102180 | 1.0D | BS | 14 (AIRCON) | S/JOINT SJ21 |

### C1739 — Switch-Column

- **Location:** Underside of steering column
- **Housing part no.:** AFU3574 | **Colour:** NATURAL | **Cavities:** 8WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10002 | 2.0D | U | 139L (LHD VEHICLES) | S/JOINT SJ38 |
| 2 | AFU3572 | 0.5D | GW | 139L (LHD VEHICLES) | C0287 |
| 3 | YPL10002 | 1.5D | LGN | 139L (LHD VEHICLES) | S/JOINT SJ79 |
| 4 | AFU3572 | 0.5D | GR | 139L (LHD VEHICLES) | C0287 |
| 5 | YPL10002 | 2.0D | UW | 139L (LHD VEHICLES) | C0581L |
| 6 | YPL10002 | 1.5D | UR | 139L (LHD VEHICLES) | C0581L |
| 7 | YPL10002 | 1.5D | NP | 139L (LHD VEHICLES) | C0580L |
| 8 | YPL10002 | 1.5D | PB | 139L (LHD VEHICLES) | C0287 |

### C1740 — Switch-Wash/wipe-Windscreen

- **Location:** Underside of steering column
- **Housing part no.:** YPC10038 | **Colour:** NATURAL | **Cavities:** 6WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10002 | 2.0D | ULG | 139L (LHD VEHICLES) | C1510 |
| 2 | YPL10002 | 1.5D | LGB | 139L (LHD VEHICLES) | C0285 |
| 3 | YPL10002 | 1.5D | WG | 139L (LHD VEHICLES) | C0303L |
| 4 | YPL10002 | 2.0D | YLG | 139L (LHD VEHICLES) | C0303L |
| 5 | YPL10002 | 2.0D | RLG | 139L (LHD VEHICLES) | C1510 |
| 6 | YPL10002 | 2.0D | WG | 139L (LHD VEHICLES) | S/JOINT SJ45 |

### C1741 — Switch-Fog guard-lamp-Rear

- **Location:** Instrument panel-Center
- **Housing part no.:** YPC10523 | **Colour:** BLACK | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3752 | 0.5D | BS | 200R (RHD VEHICLES) | C0543 |
| 2 | AFU3752 | 0.5D | RO | 200R (RHD VEHICLES) | C0286 |
| 4 | AFU3752 | 0.5D | B | 200R (RHD VEHICLES) | C0289 |
| 5 | AFU3753 | 1.0D | RY | 200R (RHD VEHICLES) | S/JOINT SJ47 |

### C1745 — Turn signal indicator/ hazard flasher lamp-Rear-LH

- **Location:** LH rear of vehicle
- **Housing part no.:** YPC10070 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 1.5D | B | 772 (130 PUMA ENGINE) | S/JOINT SJ1 |
| 1 | AFU3802 | 1.5D | B | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ1 |
| 2 | AFU3802 | 1.5D | GR | 772 (130 PUMA ENGINE) | S/JOINT SJ22 |
| 2 | AFU3802 | 1.5D | GR | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ7 |

### C1756 — Turn signal indicator/ hazard flasher lamp-Rear-RH

- **Location:** RH rear of vehicle
- **Housing part no.:** YPC10070 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 1.5D | B | 772 (130 PUMA ENGINE) | S/JOINT SJ26 |
| 1 | AFU3802 | 1.5D | B | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ4 |
| 2 | AFU3802 | 1.5D | GW | 772 (130 PUMA ENGINE) | S/JOINT SJ25 |
| 2 | AFU3802 | 1.5D | GW | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ6 |

### C1759 — Chassis harness to main harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC803300 | **Colour:** GREY | **Cavities:** 24WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ500310 | 2.5D | P | 771 (110 PUMA ENGINE) | C0929 |
| 1 | YPJ500310 | 2.5D | P | 985 (110 PUMA ENGINE HCPU) | C1305 |
| 2 | YPJ800250 | 0.5D | BU | 771 (110 PUMA ENGINE) | C0309 |
| 3 | YPJ800250 | 0.5D | BO | 771 (110 PUMA ENGINE) | C0311 |
| 5 | YPJ800250 | 0.75D | RB | 771 (110 PUMA ENGINE) | S/JOINT SJ18 |
| 5 | YPJ800250 | 0.75D | RB | 985 (110 PUMA ENGINE HCPU) | C0490 |
| 6 | YPJ800250 | 0.75D | GO | 771 (110 PUMA ENGINE) | C0115 |
| 6 | YPJ800250 | 0.75D | GO | 985 (110 PUMA ENGINE HCPU) | C0115 |
| 7 | YPJ800250 | 0.75D | YP | 771 (110 PUMA ENGINE) | C0115 |
| 7 | YPJ800250 | 0.75D | YP | 985 (110 PUMA ENGINE HCPU) | C0115 |
| 8 | YPJ500140 | 1.5D | S | 771 (110 PUMA ENGINE) | C2119 |
| 8 | YPJ500140 | 1.5D | S | 985 (110 PUMA ENGINE HCPU) | C2120 |
| 9 | YPJ500140 | 1.5D | RY | 771 (110 PUMA ENGINE) | C0929 |
| 9 | YPJ500140 | 1.5D | RY | 985 (110 PUMA ENGINE HCPU) | C1305 |
| 10 | YPJ500140 | 1.5D | GR | 771 (110 PUMA ENGINE) | S/JOINT SJ16 |
| 10 | YPJ500140 | 1.5D | GR | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ7 |
| 11 | YPJ500140 | 1.5D | GW | 771 (110 PUMA ENGINE) | S/JOINT SJ17 |
| 11 | YPJ500140 | 1.5D | GW | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ6 |
| 12 | YPJ500140 | 1.5D | GP | 771 (110 PUMA ENGINE) | S/JOINT SJ20 |
| 12 | YPJ500140 | 1.5D | GP | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ5 |
| 13 | YPJ500310 | 2.5D | NS | 771 (110 PUMA ENGINE) | C0115 |
| 13 | YPJ500310 | 2.5D | NS | 985 (110 PUMA ENGINE HCPU) | C0115 |
| 14 | YPJ800250 | 0.5D | BG | 771 (110 PUMA ENGINE) | C0308 |
| 15 | YPJ800250 | 0.5D | BY | 771 (110 PUMA ENGINE) | C0310 |
| 16 | YPJ800250 | 0.75D | RO | 771 (110 PUMA ENGINE) | S/JOINT SJ15 |
| 16 | YPJ800250 | 0.75D | RO | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ8 |
| 17 | YPJ800250 | 0.75D | BG | 771 (110 PUMA ENGINE) | C0704 |
| 21 | YPJ500140 | 1.5D | W | 771 (110 PUMA ENGINE) | C2122 |
| 21 | YPJ500140 | 1.5D | W | 985 (110 PUMA ENGINE HCPU) | C2121 |
| 22 | YPJ500140 | 1.5D | GN | 771 (110 PUMA ENGINE) | C0929 |
| 22 | YPJ500140 | 1.5D | GN | 985 (110 PUMA ENGINE HCPU) | C1305 |
| 23 | YPJ500140 | 1.5D | WB | 771 (110 PUMA ENGINE) | C0704 |
| 24 | YPJ500220 | 1.0D | WG | 771 (110 PUMA ENGINE) | C0704 |

### C1763 — Chassis harness to main harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC803300 | **Colour:** GREY | **Cavities:** 24WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ500310 | 2.5D | P | 772 (130 PUMA ENGINE) | C1305 |
| 5 | YPJ800250 | 0.75D | RB | 772 (130 PUMA ENGINE) | S/JOINT SJ23 |
| 6 | YPJ800250 | 0.75D | GO | 772 (130 PUMA ENGINE) | C0115 |
| 7 | YPJ800250 | 0.75D | YP | 772 (130 PUMA ENGINE) | C0115 |
| 8 | YPJ500140 | 1.5D | S | 772 (130 PUMA ENGINE) | C2120 |
| 9 | YPJ500140 | 1.5D | RY | 772 (130 PUMA ENGINE) | C1305 |
| 10 | YPJ500140 | 1.5D | GR | 772 (130 PUMA ENGINE) | S/JOINT SJ22 |
| 11 | YPJ500140 | 1.5D | GW | 772 (130 PUMA ENGINE) | S/JOINT SJ25 |
| 12 | YPJ500140 | 1.5D | GP | 772 (130 PUMA ENGINE) | S/JOINT SJ21 |
| 13 | YPJ500310 | 2.5D | NS | 772 (130 PUMA ENGINE) | C0115 |
| 16 | YPJ800250 | 0.75D | RO | 772 (130 PUMA ENGINE) | S/JOINT SJ24 |
| 21 | YPJ500140 | 1.5D | W | 772 (130 PUMA ENGINE) | C2121 |
| 22 | YPJ500140 | 1.5D | GN | 772 (130 PUMA ENGINE) | C1305 |

### C1947 — Ground point

- **Location:** Rear LH side of engine compartment
- **Housing part no.:** YPG900270 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 0.75D | B | 499 (LEGACY ALL CCT) | C0872 |

### C1964 — Ground point

- **Location:** Rear LH side of engine compartment
- **Housing part no.:** YPG900310 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 0.75D | B | 254 (ENGINE MANAGEMENT DIESEL) | C0190 |

### C1964 — Ground point

- **Location:** RH side of transfer box
- **Housing part no.:** YPG101220 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 2.5D | B | 770 (90 PUMA ENGINE) | C0114 |

### C1967 — Ground point

- **Location:** RH side of transfer box
- **Housing part no.:** YPG101220 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 2.5D | B | 771 (110 PUMA ENGINE) | C0115 |
| 1 | - | 2.5D | B | 985 (110 PUMA ENGINE HCPU) | C0115 |

### C1968 — Ground point

- **Location:** RH side of transfer box
- **Housing part no.:** YPG101220 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 2.5D | B | 772 (130 PUMA ENGINE) | C0115 |

### C1984 — Motor-Lock-Tail door

- **Location:** Base of 'D' post RH side
- **Housing part no.:** AFU3635 | **Colour:** NATURAL | **Cavities:** 2WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10027 | 1.5D | K | 907 (CDL 90 HARDTOP) | C0259 |
| 2 | YPL10027 | 1.5D | O | 907 (CDL 90 HARDTOP) | C0259 |

### C1986 — Rear interior lamp harness to tailgate harness

- **Location:** Base of 'D' post RH side
- **Housing part no.:** AFU3635 | **Colour:** NATURAL | **Cavities:** 2WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL10027 | 1.5D | K | 905 (CDL 90 ST WAGON) | C0259 |
| 2 | YPL10027 | 1.5D | O | 905 (CDL 90 ST WAGON) | C0259 |

### C1988 — Tailgate harness to interior lamp harness

- **Location:** Base of 'D' post RH side
- **Housing part no.:** AFU3584 | **Colour:** NATURAL | **Cavities:** 2WY
- **Harness:** TAILDOOR HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | DBP8550 | 0.5D | K | 767 (CENTRAL DOOR LOCKING) | C0617 |
| 2 | DBP8550 | 0.5D | O | 767 (CENTRAL DOOR LOCKING) | C0617 |

### C1989 — Main harness to rear door link harness

- **Location:** In RH 'B' post
- **Housing part no.:** YPC500360 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** C/POST ASSY REAR SIDE DOORS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101500 | 0.5D | O | 767 (CENTRAL DOOR LOCKING) | S/JOINT SJ5 |
| 2 | YPL101500 | 0.5D | K | 767 (CENTRAL DOOR LOCKING) | S/JOINT SJ6 |

### C1990 — Rear door link harness to main harness

- **Location:** In LH 'B' post
- **Housing part no.:** YPC110710 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** REAR DOOR HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ100640 | 0.75D | O | 499 (LEGACY ALL CCT) | C1996 |
| 2 | YPJ100640 | 0.75D | K | 499 (LEGACY ALL CCT) | C1996 |

### C1991 — Lamp-Interior-Rear

- **Location:** Rear of headlining
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5D | B | 902 (90 CWS) | C0259 |

### C1992 — Switch-Luggage compartment-Tail door

- **Location:** Base of 'D' post RH side
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5D | PU | 903 (110 CWS) | C0259 |

### C1993 — Switch-Luggage compartment-Tail door

- **Location:** Base of 'D' post RH side
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5D | PU | 909 (CDL 90 HARDTOP SWITCH) | C0259 |

### C1994 — Switch-Luggage compartment-Tail door

- **Location:** Base of 'D' post RH side
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** ROOF FRONT HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5D | PU | 910 (CDL 110 HARDTOP SWITCH) | C0259 |

### C1996 — Motor-Central door locking-Rear

- **Location:** Behind rear door trim panel
- **Housing part no.:** YPC500140 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** REAR DOOR HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL000080 | 0.75D | O | 499 (LEGACY ALL CCT) | C1990 |
| 2 | YPL000080 | 0.75D | K | 499 (LEGACY ALL CCT) | C1990 |

<!-- connector group C2xx -->

### C2004 — Main harness to rear door link harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC10272 | **Colour:** WHITE | **Cavities:** 3WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ10015 | 1.0D | K | 767 (CENTRAL DOOR LOCKING) | S/JOINT SJ78 |
| 2 | YPJ10014 | 0.5D | PU | 22 (ANTI-THEFT ALARM) | S/JOINT SJ54 |
| 3 | YPJ10015 | 1.0D | O | 767 (CENTRAL DOOR LOCKING) | S/JOINT SJ77 |

### C2005 — Rear door link harness to main harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC10227 | **Colour:** WHITE | **Cavities:** 3WY
- **Harness:** C/POST ASSY REAR SIDE DOORS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3753 | 1.0D | K | 767 (CENTRAL DOOR LOCKING) | S/JOINT SJ6 |
| 2 | AFU3753 | 1.0D | PU | 499 (LEGACY ALL CCT) | S/JOINT SJ1 |
| 3 | AFU3753 | 1.0D | O | 767 (CENTRAL DOOR LOCKING) | S/JOINT SJ5 |

### C2006 — Heated windshield

- **Location:** Instrument panel-right-upper
- **Housing part no.:** AAU1010 | **Colour:** BLACK | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | ADU9568 | 2.5D | B | 766 (COLD CLIMATE PACK) | S/JOINT SJ20 |

### C2007 — Switch-Door-RH

- **Location:** RH 'A' post
- **Housing part no.:** ADU8339 | **Colour:** NATURAL | **Cavities:** 1WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3262 | 0.5H | SW | 22R (ANTI-THEFT ALARM) | C0061R |
| 1 | AFU3262 | 0.5H | PU | 22L (ANTI-THEFT ALARM) | S/JOINT SJ54 |

### C2008 — Main harness to rear door link harness

- **Location:** In LH 'B' post
- **Housing part no.:** YPC500360 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** C/POST ASSY REAR SIDE DOORS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL101500 | 0.5D | O | 767 (CENTRAL DOOR LOCKING) | S/JOINT SJ5 |
| 2 | YPL101500 | 0.5D | K | 767 (CENTRAL DOOR LOCKING) | S/JOINT SJ6 |

### C2119 — Lamp-Fog-reverse-RH

- **Location:** RH rear of vehicle
- **Housing part no.:** YPC10208 | **Colour:** BLUE | **Cavities:** 2WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 1.5D | B | 771 (110 PUMA ENGINE) | S/JOINT SJ3 |
| 1 | AFU3802 | 1.5D | B | 770 (90 PUMA ENGINE) | S/JOINT SJ2 |
| 2 | AFU3802 | 1.5D | S | 770 (90 PUMA ENGINE) | C0390 |
| 2 | AFU3802 | 1.5D | S | 771 (110 PUMA ENGINE) | C1759 |

### C2120 — Lamp-Fog-reverse-RH

- **Location:** RH rear of vehicle
- **Housing part no.:** YPC10208 | **Colour:** BLUE | **Cavities:** 2WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 2.0D | B | 772 (130 PUMA ENGINE) | S/JOINT SJ26 |
| 1 | AFU3802 | 2.0D | B | 985 (110 PUMA ENGINE HCPU) | S/JOINT SJ4 |
| 2 | AFU3802 | 1.5D | S | 772 (130 PUMA ENGINE) | C1763 |
| 2 | AFU3802 | 1.5D | S | 985 (110 PUMA ENGINE HCPU) | C1759 |

### C2121 — Lamp-Fog-reverse-LH

- **Location:** LH rear of vehicle
- **Housing part no.:** YPC10208 | **Colour:** BLUE | **Cavities:** 2WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 1.5D | B | 772 (130 PUMA ENGINE) | C0139 |
| 1 | AFU3802 | 1.5D | B | 985 (110 PUMA ENGINE HCPU) | C0139 |
| 2 | AFU3802 | 1.5D | W | 772 (130 PUMA ENGINE) | C1763 |
| 2 | AFU3802 | 1.5D | W | 985 (110 PUMA ENGINE HCPU) | C1759 |

### C2122 — Lamp-Fog-reverse-LH

- **Location:** LH rear of vehicle
- **Housing part no.:** YPC10208 | **Colour:** BLUE | **Cavities:** 2WY
- **Harness:** CHASSIS HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | AFU3802 | 1.5D | B | 771 (110 PUMA ENGINE) | S/JOINT SJ28 |
| 1 | AFU3802 | 1.5D | B | 770 (90 PUMA ENGINE) | S/JOINT SJ27 |
| 2 | AFU3802 | 1.5D | W | 770 (90 PUMA ENGINE) | C0390 |
| 2 | AFU3802 | 1.5D | W | 771 (110 PUMA ENGINE) | C1759 |

### C2251 — Fuel rail temperature sensor

- **Location:** LH side of engine
- **Housing part no.:** AU5T-14A464-DBA | **Colour:**  | **Cavities:** 
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 0.5 | G | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 2 | - | 0.5 | GW | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |

### C2256 — Sensor Engine Coolant Temperature(ECT)

- **Location:** Front LH side of engine compartment
- **Housing part no.:** YPC909170 | **Colour:** GREY | **Cavities:** 2WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL801120 | 0.5 | Y | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 2 | YPL801120 | 0.5 | NG | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |

### C2257 — Sensor-Oil temperature-level

- **Location:** RH side of engine
- **Housing part no.:** YPC910250 | **Colour:** BLACK | **Cavities:** 3WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL902720 | 0.75 | GP | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 2 | YPL902720 | 0.75 | NY | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 3 | YPL902720 | 0.75 | OS | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |

### C2467 — Sensor-Pressure-Fuel rail

- **Location:** Top of engine - LH side
- **Housing part no.:** YPC909090 | **Colour:** BLACK | **Cavities:** 3WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL102230 | 0.75 | OU | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 2 | YPL102230 | 0.75 | UN | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |
| 3 | YPL102230 | 0.75 | NU | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |

### C2518 — Engine control-module (ECM)

- **Location:** Rear RH side of engine compartment
- **Housing part no.:** YPC804170 | **Colour:** BROWN | **Cavities:** 53WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 3 | YPL802000 | 1.0D | W | 254 (ENGINE MANAGEMENT DIESEL) | C1559 |
| 6 | YPL801990 | 0.75D | OY | 254L (ENGINE MANAGEMENT DIESEL) | C2870L |
| 6 | YPL801990 | 0.75D | OY | 254R (ENGINE MANAGEMENT DIESEL) | C2870R |
| 8 | YPL104080 | 0.5D | R | 254 (ENGINE MANAGEMENT DIESEL) | C2741 |
| 9 | YPL104080 | 0.5D | PS | 254 (ENGINE MANAGEMENT DIESEL) | C0448 |
| 11 | YPL104080 | 0.5D | GN | 254L (ENGINE MANAGEMENT DIESEL) | C2870L |
| 11 | YPL104080 | 0.5D | GN | 254R (ENGINE MANAGEMENT DIESEL) | C2870R |
| 13 | YPL104080 | 0.5D | SU | 254 (ENGINE MANAGEMENT DIESEL) | C1559 |
| 14 | YPL104080 | 0.5D | R | 254 (ENGINE MANAGEMENT DIESEL) | C1559 |
| 15 | YPL104080 | 0.5D | U | 254 (ENGINE MANAGEMENT DIESEL) | C0448 |
| 16 | YPL104080 | 0.5D | Y | 254 (ENGINE MANAGEMENT DIESEL) | C1559 |
| 19 | YPL104080 | 0.5D | RO | 254 (ENGINE MANAGEMENT DIESEL) | C3693 |
| 20 | YPL104080 | 0.75D | O | 499 (LEGACY ALL CCT) | C2518 |
| 22 | YPL104080 | 0.5D | RU | 254 (ENGINE MANAGEMENT DIESEL) | C3691 |
| 24 | YPL104080 | 0.5D | YP | 254 (ENGINE MANAGEMENT DIESEL) | C0448 |
| 27 | YPL104080 | 0.5D | B | 254 (ENGINE MANAGEMENT DIESEL) | C1559 |
| 30 | YPL801990 | 0.75D | B | 254 (ENGINE MANAGEMENT DIESEL) | C2741 |
| 33 | YPL104080 | 0.5D | B | 254 (ENGINE MANAGEMENT DIESEL) | C3691 |
| 34 | YPL104080 | 0.5D | B | 254 (ENGINE MANAGEMENT DIESEL) | C3692 |
| 37 | YPL104080 | 0.5D | U | 254 (ENGINE MANAGEMENT DIESEL) | C2741 |
| 38 | YPL104080 | 0.5D | SP | 254 (ENGINE MANAGEMENT DIESEL) | C0448 |
| 42 | YPL801990 | 0.75D | O | 499 (LEGACY ALL CCT) | C2518 |
| 44 | YPL104080 | 0.5D | B | 254 (ENGINE MANAGEMENT DIESEL) | C0448 |
| 45 | YPL104080 | 0.5D | B | 254 (ENGINE MANAGEMENT DIESEL) | C3693 |
| 47 | YPL104080 | 0.5D | RB | 254 (ENGINE MANAGEMENT DIESEL) | C3692 |

### C2519 — Actuator-Vane VGT

- **Location:** RH side of engine
- **Housing part no.:** YPC909760 | **Colour:** BLACK | **Cavities:** 5WY
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL102230 | 0.75 | W | VNT | C0411 |
| 2 | YPL102230 | 0.75 | U | VNT | C0411 |
| 3 | - | 0.5 | GW | VNT | C0411 |
| 4 | - | 0.5 | PN | VNT | C0411 |
| 5 | - | 0.5 | WO | VNT | C0411 |

### C2583 — Engine harness to glow plug harness

- **Location:** Top of engine - LH side
- **Housing part no.:** 6C1T-14A464-JDA | **Colour:**  | **Cavities:** 
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| A | - | 2.5 | SP | 254 (ENGINE MANAGEMENT DIESEL) | C0189 |
| B | - | 2.5 | UN | 254 (ENGINE MANAGEMENT DIESEL) | C0189 |
| C | - | 2.5 | PW | 254 (ENGINE MANAGEMENT DIESEL) | C0189 |
| D | - | 2.5 | YU | 254 (ENGINE MANAGEMENT DIESEL) | C0189 |

### C2741 — Sensor-Differential pressure

- **Location:** Rear RH side of engine compartment
- **Housing part no.:** YPC903360 | **Colour:** DARK GREY | **Cavities:** 3WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500560 | 0.5D | R | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |
| 2 | YPL500570 | 0.75D | B | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |
| 3 | YPL500560 | 0.5D | U | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |

### C2870L — Sensor-Temperature-Air charge

- **Location:** LH side of engine compartment
- **Housing part no.:** YPC804180 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL905580 | 0.5D | GN | 254L (ENGINE MANAGEMENT DIESEL) | C2518 |
| 2 | YPL905580 | 0.75D | OY | 254L (ENGINE MANAGEMENT DIESEL) | C2518 |

### C2870R — Sensor-Temperature-Air charge

- **Location:** LH side of engine compartment
- **Housing part no.:** YPC804180 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL905580 | 0.5D | GN | 254R (ENGINE MANAGEMENT DIESEL) | C2518 |
| 2 | YPL905580 | 0.75D | OY | 254R (ENGINE MANAGEMENT DIESEL) | C2518 |

<!-- connector group C3xx -->

### C3307 — Earth-Gearbox

- **Location:** LH side of gearbox
- **Housing part no.:** YPG800450 | **Colour:** TIN PLATED | **Cavities:** 1WY
- **Harness:** BATTERY NEGATIVE HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 50.0D | B | 499 (LEGACY ALL CCT) | C1661 |

### C3355 — Glow plug harness to engine harness

- **Location:** LH side of engine
- **Housing part no.:** 6C1T-14A624-JDA | **Colour:**  | **Cavities:** 
- **Harness:** GLOWPLUG LINK HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| B | - | 2.5D | UN | 254 (ENGINE MANAGEMENT DIESEL) | C0477 |
| C | - | 2.5D | PW | 254 (ENGINE MANAGEMENT DIESEL) | C0478 |
| D | - | 2.5D | YU | 254 (ENGINE MANAGEMENT DIESEL) | C0479 |
| A | - | 2.5D | SP | 254 (ENGINE MANAGEMENT DIESEL) | C0476 |

### C3356 — Valve-Control-Fuel volume

- **Location:** LH side of engine
- **Housing part no.:** AU5T-14A464-BBA | **Colour:**  | **Cavities:** 
- **Harness:** ENGINE DIESEL HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | - | 0.75 | PN | 254 (ENGINE MANAGEMENT DIESEL) | C0162 |
| 2 | - | 0.75 | UO | 254 (ENGINE MANAGEMENT DIESEL) | C0411 |

### C3416L — Relay-Window-lift

- **Location:** Behind LH side of Instrument panel — LHD condition illustrated
- **Housing part no.:** AFU3271 | **Colour:** YELLOW | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 30 | YPL10081 | 4.0D | NR | 247L (WINDOW LIFT) | C3768 |
| 30 | YPL10081 | 4.0D | NR | 95L (WIPERS & WASHERS) | C3768 |
| 85 | AFU3119 | 0.5D | WG | 247L (WINDOW LIFT) | C0285 |
| 85 | AFU3119 | 0.5D | WG | 95L (WIPERS & WASHERS) | C0285 |
| 86 | AFU3120 | 1.5D | B | 247L (WINDOW LIFT) | C0289 |
| 86 | AFU3120 | 1.5D | B | 95L (WIPERS & WASHERS) | C0289 |
| 87 | YPL10081 | 4.0D | NS | 95L (WIPERS & WASHERS) | C0581L |
| 87 | YPL10081 | 4.0D | NS | 247L (WINDOW LIFT) | S/JOINT SJ16 |

### C3416R — Relay-Window-lift

- **Location:** Behind RH side of Instrument panel — RHD condition illustrated
- **Housing part no.:** AFU3271 | **Colour:** YELLOW | **Cavities:** 5WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 30 | YPL10081 | 4.0D | NR | 247R (WINDOW LIFT) | C3768 |
| 30 | YPL10081 | 4.0D | NR | 95R (WIPERS & WASHERS) | C3768 |
| 85 | AFU3119 | 0.5D | WG | 247R (WINDOW LIFT) | C0285 |
| 85 | AFU3119 | 0.5D | WG | 95R (WIPERS & WASHERS) | C0285 |
| 86 | AFU3120 | 1.5D | B | 247R (WINDOW LIFT) | C0289 |
| 86 | AFU3120 | 1.5D | B | 95R (WIPERS & WASHERS) | C0289 |
| 87 | YPL10081 | 4.0D | NS | 247R (WINDOW LIFT) | S/JOINT SJ15 |
| 87 | YPL10081 | 4.0D | NS | 95R (WIPERS & WASHERS) | C0581R |

### C3565 — Heater-Engine breather pipe

- **Location:** RH side of engine compartment
- **Housing part no.:** YPC904130 | **Colour:** DARK GREY | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500470 | 0.75D | B | 139L (LHD VEHICLES) | S/JOINT SJ13 |
| 2 | YPL500470 | 0.75D | W | 139L (LHD VEHICLES) | C0580L |

### C3690 — Sensor-Pressure-Air Conditioning

- **Location:** Rear LH side of engine compartment
- **Housing part no.:** YPC910930 | **Colour:** BLACK | **Cavities:** 3WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL102660 | 0.75D | B | 14 (AIRCON) | C0872 |
| 2 | YPL102660 | 0.75D | U | 14 (AIRCON) | C0872 |
| 3 | YPL102660 | 0.75D | R | 14 (AIRCON) | C0872 |

### C3691 — Sensor-Temperature-Exhaust gas-1

- **Location:** Above gearbox
- **Housing part no.:** YPC903360 | **Colour:** DARK GREY | **Cavities:** 3WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500530 | 0.5D | RU | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |
| 3 | YPL500530 | 0.5D | B | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |

### C3692 — Sensor-Temperature-Exhaust gas-2

- **Location:** Above gearbox
- **Housing part no.:** YPC500550 | **Colour:** BLACK | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500530 | 0.5D | RB | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |
| 2 | YPL500530 | 0.5D | B | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |

### C3693 — Sensor-Temperature-Exhaust gas-3

- **Location:** Above gearbox
- **Housing part no.:** YPC903110 | **Colour:** DARK GREY | **Cavities:** 2WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500530 | 0.5D | RO | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |
| 2 | YPL500530 | 0.5D | B | 254 (ENGINE MANAGEMENT DIESEL) | C2518 |

### C3762 — Main harness to engine compartment harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC911980 | **Colour:** GREY | **Cavities:** 4WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL901130 | 2.5D | NW | 9 (ABS LH) | C0501L |
| 1 | YPL901130 | 2.5D | NW | 10 (ABS RH) | C0501R |
| 2 | YPL901140 | 4.0D | NR | 9 (ABS LH) | C0501L |
| 2 | YPL901140 | 4.0D | BR | 10 (ABS RH) | C0501R |
| 3 | YPL901020 | 6.0D | NW | 139L (LHD VEHICLES) | C0028L |
| 3 | YPL901020 | 6.0D | NW | 200R (RHD VEHICLES) | C0028R |
| 4 | YPL901020 | 6.0D | YR | 499 (LEGACY ALL CCT) | C0190 |

### C3763 — Engine compartment harness to main harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC803390 | **Colour:** LIGHT GREY | **Cavities:** 4WY
- **Harness:** ENGINE COMPARTMENT FUSE BOX HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ900160 | 2.5D | NW | 1 (ABS) | C0570C |
| 2 | YPJ900170 | 4.0D | BR | 1 (ABS) | C0570B |
| 3 | YPJ900530 | 6.0D | NW | 499 (LEGACY ALL CCT) | C0570B |
| 4 | YPJ900530 | 6.0D | YR | 499 (LEGACY ALL CCT) | C0570B |

### C3764 — Main harness to engine compartment harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC803370 | **Colour:** LIGHT GREY | **Cavities:** 8WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500450 | 2.5D | NU | 200R (RHD VEHICLES) | C0041 |
| 1 | YPL500450 | 2.5D | NU | 139L (LHD VEHICLES) | C1082 |
| 2 | YPL500450 | 2.5D | NP | 766L (COLD CLIMATE PACK) | C0994L |
| 2 | YPL500450 | 2.5D | NP | 766R (COLD CLIMATE PACK) | C0994R |
| 3 | YPL500450 | 2.5D | BG | 14 (AIRCON) | C0280A |
| 4 | YPL500450 | 2.5D | NO | 499 (LEGACY ALL CCT) | S/JOINT SJ30 |
| 5 | YPL500450 | 2.5D | NS | 254 (ENGINE MANAGEMENT DIESEL) | C0376 |
| 6 | YPL500450 | 2.5D | NR | 499 (LEGACY ALL CCT) | C0448 |
| 7 | YPL500450 | 2.5D | U | 200R (RHD VEHICLES) | C0041 |
| 7 | YPL500450 | 2.5D | U | 139L (LHD VEHICLES) | C1082 |
| 8 | YPL500450 | 2.5D | UR | 139L (LHD VEHICLES) | C0282L |
| 8 | YPL500450 | 2.5D | UR | 200R (RHD VEHICLES) | C0282R |

### C3765 — Engine compartment harness to main harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC804550 | **Colour:** LIGHT GREY | **Cavities:** 8WY
- **Harness:** ENGINE COMPARTMENT FUSE BOX HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ500310 | 2.5D | NU | 499 (LEGACY ALL CCT) | S/JOINT SJ3 |
| 2 | YPJ500310 | 2.5D | NP | 766 (COLD CLIMATE PACK) | C0570C |
| 3 | YPJ500310 | 2.5D | BG | 14 (AIRCON) | C0570J |
| 4 | YPJ500310 | 2.5D | NO | 499 (LEGACY ALL CCT) | C0570H |
| 5 | YPJ500310 | 2.5D | NS | 254 (ENGINE MANAGEMENT DIESEL) | C0570G |
| 6 | YPJ500310 | 2.5D | NR | 499 (LEGACY ALL CCT) | C0570G |
| 7 | YPJ500310 | 2.5D | U | 499 (LEGACY ALL CCT) | C0570J |
| 8 | YPJ500310 | 2.5D | UR | 499 (LEGACY ALL CCT) | C0570J |

### C3766 — Main harness to engine compartment harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC803270 | **Colour:** BLACK | **Cavities:** 24WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500450 | 2.5D | NK | 139L (LHD VEHICLES) | C0582L |
| 1 | YPL500450 | 2.5D | NK | 200R (RHD VEHICLES) | C0582R |
| 2 | YPL500360 | 0.5D | RG | 499 (LEGACY ALL CCT) | S/JOINT SJ70 |
| 3 | YPL500360 | 0.5D | WG | 254 (ENGINE MANAGEMENT DIESEL) | C0195 |
| 4 | YPL500360 | 0.5D | UB | 14 (AIRCON) | C0872 |
| 5 | YPL500360 | 0.5D | RB | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ71 |
| 6 | YPL500360 | 0.5D | WB | 499 (LEGACY ALL CCT) | C0285 |
| 7 | YPL500360 | 0.75D | BO | 499 (LEGACY ALL CCT) | C0872 |
| 8 | YPL500510 | 1.0D | G | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ31 |
| 9 | YPL500510 | 1.0D | RG | 254 (ENGINE MANAGEMENT DIESEL) | S/JOINT SJ17 |
| 10 | YPL500510 | 1.0D | LGP | 254 (ENGINE MANAGEMENT DIESEL) | C0163 |
| 12 | YPL500520 | 1.5D | WB | 499 (LEGACY ALL CCT) | C0376 |
| 13 | YPL500450 | 2.5D | P | 499 (LEGACY ALL CCT) | C0376 |
| 14 | YPL500360 | 0.5D | BS | 14 (AIRCON) | S/JOINT SJ21 |
| 15 | YPL500360 | 0.75D | PW | 14 (AIRCON) | C0872 |
| 16 | YPL500360 | 0.75D | U | 254 (ENGINE MANAGEMENT DIESEL) | C0872 |
| 17 | YPL500360 | 0.5D | UR | 499 (LEGACY ALL CCT) | C0872 |
| 21 | YPL500510 | 1.0D | U | 14R (AIRCON) | S/JOINT SJ27 |
| 21 | YPL500510 | 1.0D | U | 14L (AIRCON) | S/JOINT SJ26 |
| 22 | YPL500520 | 1.5D | BG | 14 (AIRCON) | C0448 |
| 23 | YPL500520 | 1.5D | B | 499 (LEGACY ALL CCT) | S/JOINT SJ11 |
| 24 | YPL500450 | 2.0D | WG | 139L (LHD VEHICLES) | S/JOINT SJ45 |
| 24 | YPL500450 | 2.0D | WG | 200R (RHD VEHICLES) | S/JOINT SJ32 |

### C3767 — Engine compartment harness to main harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC803290 | **Colour:** BLACK | **Cavities:** 24WY
- **Harness:** ENGINE COMPARTMENT FUSE BOX HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ500310 | 2.5D | NK | 499 (LEGACY ALL CCT) | C0570B |
| 2 | YPJ800250 | 0.5D | RG | 254 (ENGINE MANAGEMENT DIESEL) | C0570C |
| 3 | YPJ800250 | 0.5D | WG | 499 (LEGACY ALL CCT) | C0570C |
| 4 | YPJ800250 | 0.5D | UB | 14 (AIRCON) | C0570J |
| 5 | YPJ800250 | 0.5D | RB | 254 (ENGINE MANAGEMENT DIESEL) | C0570F |
| 6 | YPJ800250 | 0.5D | WB | 499 (LEGACY ALL CCT) | C0570F |
| 7 | YPJ800250 | 0.75D | BO | 1 (ABS) | C0570G |
| 8 | YPJ500160 | 1.0D | G | 254 (ENGINE MANAGEMENT DIESEL) | C0570D |
| 9 | YPJ500160 | 1.0D | RG | 499 (LEGACY ALL CCT) | C0570D |
| 10 | YPJ500160 | 1.0D | LGP | 499 (LEGACY ALL CCT) | C0570C |
| 11 | YPJ500160 | 1.0D | WG | 499 (LEGACY ALL CCT) | C0570F |
| 12 | YPJ500140 | 1.5D | WB | 499 (LEGACY ALL CCT) | C0570F |
| 13 | YPJ500310 | 2.5D | P | 499 (LEGACY ALL CCT) | C0570C |
| 14 | YPJ800250 | 0.5D | BS | 14 (AIRCON) | C0570E |
| 15 | YPJ800250 | 0.75D | BS | 14 (AIRCON) | C0570E |
| 16 | YPJ800250 | 0.75D | U | 254 (ENGINE MANAGEMENT DIESEL) | C0570G |
| 17 | YPJ800250 | 0.5D | UR | 499 (LEGACY ALL CCT) | S/JOINT SJ29 |
| 21 | YPJ500160 | 1.0D | U | 14 (AIRCON) | C0570E |
| 22 | YPJ500140 | 1.5D | BG | 14 (AIRCON) | C0570E |
| 23 | YPJ500140 | 1.5D | B | 499 (LEGACY ALL CCT) | S/JOINT S22 |

### C3768 — Main harness to engine compartment harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC800050 | **Colour:** DARK GREY | **Cavities:** 4WY
- **Harness:** MAIN LH + RH HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPJ900210 | 4.0D | WR | 200R (RHD VEHICLES) | C0090R |
| 1 | YPJ900210 | 4.0D | WR | 139L (LHD VEHICLES) | C0090L |
| 2 | YPJ900210 | 4.0D | NR | 247L (WINDOW LIFT) | C3416L |
| 2 | YPJ900210 | 4.0D | NR | 247R (WINDOW LIFT) | C3416R |
| 2 | YPJ900210 | 4.0D | NR | 95L (WIPERS & WASHERS) | C3416L |
| 2 | YPJ900210 | 4.0D | NR | 95R (WIPERS & WASHERS) | C3416R |
| 3 | YPJ900210 | 4.0D | N | 139L (LHD VEHICLES) | C0580L |
| 3 | YPJ900210 | 4.0D | N | 200R (RHD VEHICLES) | C0580R |
| 4 | YPJ900210 | 4.0D | W | 139L (LHD VEHICLES) | S/JOINT SJ3 |
| 4 | YPJ900210 | 4.0D | W | 200R (RHD VEHICLES) | S/JOINT SJ4 |

### C3769 — Engine compartment harness to main harness

- **Location:** Beneath RH Front seat
- **Housing part no.:** YPC800070 | **Colour:** DARK GREY | **Cavities:** 4WY
- **Harness:** ENGINE COMPARTMENT FUSE BOX HARNESS

| Cav | Terminal | CSA | Col | Cct | Destn |
|---|---|---|---|---|---|
| 1 | YPL500800 | 4.0D | WR | 499 (LEGACY ALL CCT) | C0570G |
| 2 | YPL500800 | 4.0D | NR | 499 (LEGACY ALL CCT) | C0570B |
| 3 | YPL500800 | 4.0D | N | 499 (LEGACY ALL CCT) | C0570B |
| 4 | YPL500800 | 4.0D | W | 499 (LEGACY ALL CCT) | C0570C |
