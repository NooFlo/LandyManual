# Battery care and electrical drain testing — Defender 110 Station Wagon 2.4 TDI (2010 MY)

Extracted from the official **Battery Care Manual (JLR 13 65 10_1E, Edition 1, © 2008 Land Rover Ltd)**, supplemented by WSM section 414 (Battery, Mounting and Cables / Charging System).

## Safety (verbatim warnings)

- Battery cells contain sulphuric acid and explosive mixtures of hydrogen and oxygen gases. Batteries emit highly explosive hydrogen at all times, particularly during charging: no smoking, avoid sparks/short circuits, switch off current before making/breaking connections, ventilate the charging area, charger off when connecting/disconnecting.
- **Always disconnect the ground (negative) cable first and reconnect it last.**
- Batteries contain poisonous, highly corrosive acid: wear protective clothing, safety glasses, mask and gloves; neutralize spills (baking soda/ammonia solution); for eye contact bathe with cool clean water ~15 minutes and seek urgent medical attention.
- Never disconnect the battery with the engine running — the alternator can produce a very high transient voltage that damages electronic components. Loose/incomplete battery connections can cause the same damage.
- Battery disposal is strictly controlled; comply with local environmental regulations.

## Battery type and charging

> **CAUTION: Vehicles from 2007MY only use one type of battery: Lead Calcium.** When charging with a traction charger, the selector must be set to the correct battery type — the wrong setting results in undercharging and/or overheating.

- Test/recharge stored batteries monthly; recharge after a maximum of 3 months' storage.
- If the battery is removed/replaced, refer to WSM 414-01 for removal and installation.
- **On vehicles fitted with a Battery Monitoring System (BMS), the BMS module must be reset after installing a new battery, using an approved diagnostic system.**
- Electrolyte top-up (top-up-able types only): check level against the indicator marks; top up with **distilled water**; do not overfill. Maintenance-free batteries are sealed and cannot be topped up. (The maintenance check sheet also lists "check/top up battery electrolyte level — low maintenance battery fitted".)

## Open-circuit voltage (OCV) test thresholds

1. Remove surface charge first: if driven/charged within 24 h, switch headlamps on high beam for 5 minutes, switch off, disconnect the negative cable (unless a transit relay/transit mode is fitted), wait 10 minutes.
2. Measure OCV with a DVOM (0–20 V DC).

| Open-circuit voltage | Action |
|---|---|
| < 12.49 V | Replace battery; perform full charging system diagnosis |
| 12.49 – 12.54 V | Recharge; post-charge test — if ≤ 12.69 V after charging, replace |
| ≥ 12.55 V | Good — return to service/storage |
| Post-charge < 12.70 V (new/storage batteries) | Scrap |

In-service testing uses a Midtronics tester (select labelled CCA, temperature button; follow the result: GOOD BATTERY / GOOD RE-CHARGE / CHARGE AND RE-TEST / REPLACE-BAD CELL — do not recharge a bad-cell battery).

## Charging system test — voltage under load @ 2000 rpm

1. DVOM on 0–20 V DC across battery terminals.
2. Start engine, idle 3 minutes.
3. Switch on loads: heated front and rear screens, headlamps high beam, climate fan full speed.
4. Raise engine speed to 2000 rpm; read voltage once stable; record on the battery report form. (On BMS vehicles, use the approved diagnostic system routine instead.)

## Quiescent current (parasitic drain) testing

**Defender typical values (Appendix B, Defender 1998 onwards): shutdown period 30 minutes; battery drain < 21.0 mA.** (Higher if approved accessories such as a tracker or trailer-towing module are fitted.)

Procedure (after shutdown):
1. All loads off, ignition off; key removed.
2. Close/latch all doors, bonnet and luggage compartment lids.
3. Lock the vehicle with the remote (alarm armed — the alarm LED causes brief current peaks; take the average or ignore peaks).
4. Measure with an approved Land Rover diagnostic system with current probe, or a DVOM with clamp probe around the battery lead/junction box lead. **Do not use an in-line DVOM** on vehicles with electronic throttle.
5. Record the amperage after the 30-minute shutdown period.

If drain is excessive, clamp individual junction box leads to the suspect circuits rather than pulling fuses — modules take a long time to power down (up to 45 minutes to re-settle after a fuse pull), and a latched relay can 'reset' and hide the fault when the fuse is removed. A full quiescent-drain diagnostic routine is in the Workshop Manual Diagnosis and Testing section.

## Report forms

The manual includes New Battery and In-Service Battery report forms capturing: loose battery/hold-down clamps, corroded terminals, physical damage/leaks, low electrolyte, FEAD belt tension, surface charge removal, OCV after 10 minutes, quiescent drain (mA), Midtronics test codes, voltage under load @ 2000 rpm, vent tube fitment, battery temperature after 15 minutes — a useful checklist for any battery complaint diagnosis.
