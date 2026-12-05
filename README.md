# Printed Flexible AC Electroluminescent Humidity Indicator

**A printed, flexible AC electroluminescent (ACEL) panel that brightens in humid air — inkjet-printed electrodes and blade-coated functional layers on PET, no lithography**

[![Status](https://img.shields.io/badge/Manuscript-under_review_(J._Soc._Inf._Display)-lightgrey)]()

Laboratory-stage work by Maximilian B. Kopp. The manuscript, *Printed Flexible AC Electroluminescent Panel for Visual Indication of High Humidity*, is under review at the *Journal of the Society for Information Display*. An earlier draft called the device a "printable OLED". That term does not describe it: the emitter is a ZnS:Cu **powder phosphor** driven by an alternating field, so the device is an AC electroluminescent panel. The repository name is kept for link stability.

## Overview

A hygroscopic polymer layer on top of a coplanar-electrode ACEL stack changes how much of the applied voltage reaches the phosphor as the humidity changes, so the panel gets brighter in humid air and the humidity is read out as brightness, with no meter, processor or display. The same layer also responds to local moisture: tracing the surface with a wet fingertip lights up the path.

The panel is reported as a **prototype for visual threshold indication of high humidity**, not as a calibrated sensor. All quantitative results come from one representative device (D1).

## Device structure

![Device schematic](figures/fig1-device-schematic.png)

*(a) Layer sequence in cross-section (not to scale); all layers above the electrodes are blade-coated. (b) Top view of the coplanar interdigitated electrodes (schematic; finger number not to scale). Schematic from the submitted manuscript.*

| Layer | Method | Material as stated | Dry thickness |
|-------|--------|--------------------|---------------|
| PET substrate | cleaned (acetone, isopropyl alcohol, N₂) | plain PET, 100 µm | 100 µm |
| Interdigitated electrodes | inkjet printing, Epson R230 | silver nanoparticle ink (Mitsubishi), 0.5 mm gap | — |
| Dielectric | blade coating | LUMI-DE10U (BaTiO₃/polymer) | 30 µm |
| Emitting layer | blade coating | LUMI-AB50S (ZnS:Cu phosphor) | 40 µm |
| Humidity-responsive layer | blade coating | LUMI-MW10B (humidity-sensitive polymer) | 20 µm |

Process parameters, cure temperatures and blade gaps are in [`data/panel-fabrication-and-layers.csv`](data/panel-fabrication-and-layers.csv). The active area is 20 mm × 20 mm. Of 24 devices fabricated in the batch, 19 were functional.

## Operating principle (qualitative)

Because both electrodes lie on the substrate, the field between neighboring fingers fringes upward through the dielectric and emitting layers and reaches the top layer, which is open to ambient air. Treating the dielectric, emitter and humidity layer as impedances in series along the field path, water uptake lowers the impedance of the humidity layer, a larger share of the voltage falls across the phosphor, and the luminance, which rises steeply with the voltage across the phosphor, increases. The impedances of the individual layers were not measured, so this is a qualitative interpretation consistent with the observed brightening. It also predicts that the relative humidity response should shrink at high drive, as the luminance saturates, which is what the voltage sweep shows. See [docs/method-notes.md](docs/method-notes.md).

## Results (device D1)

Values are as stated in the manuscript's abstract and Section 5 ([`data/panel-summary-results.csv`](data/panel-summary-results.csv)). Drive: sinusoidal, 1 kHz; humidity measurements at 25 °C.

| Quantity | Value |
|----------|-------|
| Luminance at 800 Vpp, 30% RH → 90% RH | 1021 → 1550 cd/m² (+51.8%) |
| Share of the increase between 70% and 90% RH | about 90% (476 of 529 cd/m²) |
| Hysteresis (largest branch difference) | 4.35% of the luminance span, at 85% RH, with a 5 min dwell per point |
| 90% response / recovery time, 20 µm humidity layer | 27.2 s / 52.1 s |
| Bending, 500 cycles at 10 mm radius, 1400 Vpp | 88.1% of flat-state luminance retained; sheet resistance 0.85 → 1.01 Ω/sq |

The response is strongly nonlinear: luminance changes by only 18 cd/m² between 30% and 60% RH, so the device is better suited to signaling high humidity than to resolving small changes at moderate humidity.

![Wet-finger tracing](figures/fig7-wet-finger-tracing-photo.jpg)

*Localized electroluminescence on D1 (800 Vpp, 1 kHz) after the surface was traced with a wet fingertip, photographed in a dark room. Qualitative. Drive was through a 1 MΩ series resistor with the high-voltage connections isolated from the body.*

![Coated panels from the fabrication batch under room light](figures/fig2-coated-panels-under-room-light.jpg)

*Printed and coated panels on PET from the batch that included D1, with test leads attached, under room lighting. The photograph shows the coated appearance; electroluminescence is shown above.*



## Limitations

- One representative device. Device-to-device variation, reproducibility over repeated humidity cycles and long-term stability have not been established; no statistical uncertainty can be given.
- Intermediate humidity points were held for 5 min and may not be at equilibrium, so the shape of the curve between 70% and 85% RH and the hysteresis value are properties of this scan protocol. The decreasing branch lay below the increasing branch at every intermediate point, which suggests a time-dependent decrease in luminance during the sweep contributed to the difference.
- In the transient tests the device was briefly (5–8 s) exposed to room air while it was moved between chambers.
- The 0.5 mm coplanar gap needs a high drive voltage. Luminance fell steadily under repeated bending (11.9% after 500 cycles at 10 mm), so the stack is not yet adequate for applications involving repeated flexing.
- Effects of temperature and other vapors are untested. Absolute luminance depends on drive conditions and aging, so a practical indicator would need a reference region with an inert top layer on the same panel, or a threshold-type readout.
- Controls without the humidity-responsive layer, and with an inert top layer, are planned ([docs/roadmap.md](docs/roadmap.md)).

## Reproduce

```bash
python src/reproduce_stated_results.py    # arithmetic checks on data/panel-summary-results.csv (standard library only)
```

## Repository structure

```
printable-oled-humidity-sensor/
├── data/               # panel-summary-results.csv, panel-fabrication-and-layers.csv
├── docs/               # method notes and roadmap
├── figures/            # device schematic, photographs
├── src/                # reproduce_stated_results.py
├── CITATION.cff
├── README.md
├── requirements.txt
└── LICENSE
```

## Citation

Kopp, M. B. *Printed Flexible AC Electroluminescent Panel for Visual Indication of High Humidity.* Manuscript submitted to the *Journal of the Society for Information Display* (under review). See [CITATION.cff](CITATION.cff). The data availability statement of the manuscript reads: "The data supporting the findings of this study are available from the author on reasonable request."

## License

Source code in this repository is licensed under the MIT License. See [LICENSE](LICENSE). Figures and data are © Maximilian Kopp.

## Contact

**Maximilian Kopp** — [maxkopp2030@gmail.com](mailto:maxkopp2030@gmail.com) | mbk6@rice.edu | [maxkopptech.com](https://www.maxkopptech.com) | [ORCID](https://orcid.org/0009-0008-6431-8137) | [Google Scholar](https://scholar.google.com/citations?user=TrKuDMsAAAAJ) | [LinkedIn](https://www.linkedin.com/in/maxkopp)
