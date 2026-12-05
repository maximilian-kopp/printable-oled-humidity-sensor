# Method notes: printed AC electroluminescent humidity indicator

Source: the submitted manuscript (*Printed Flexible AC Electroluminescent Panel for Visual Indication of High Humidity*, under review at the *Journal of the Society for Information Display*). Laboratory stage; one representative device (D1).

## Why an electroluminescent panel can report humidity

In an AC powder-electroluminescent (ACEL) stack, an alternating field excites a ZnS-based powder phosphor dispersed in a binder, and the light output rises steeply with the voltage across the phosphor. An empirical relation commonly used for powder phosphors at fixed frequency is

L = L₀ exp[−(V₀/Vₑ)^½],

where Vₑ is the voltage across the emitting layer and L₀, V₀ are constants of the layer. If a layer on top of the stack changes its electrical properties with humidity, it modulates Vₑ and therefore the emission.

## Series-impedance picture

Represent the dielectric, emitting and humidity-responsive layers by impedances Z_d, Z_e and Z_h along the field path. A series connection gives

Vₑ = V · Z_e / (Z_d + Z_e + Z_h).

Water uptake raises both the conductance and the capacitance of a hygroscopic polymer, so Z_h decreases with relative humidity, Vₑ increases and the panel brightens. In the coplanar geometry this corresponds to the humidity layer acting increasingly as a floating top electrode that concentrates the field through the phosphor. If it instead acted mainly as a shunt in parallel with the emitting layer, a lower Z_h would reduce Vₑ and dim the panel; the observed brightening is consistent with the series picture. The impedances of the individual layers were **not** measured, so this is a qualitative interpretation.

One expectation follows: once Vₑ approaches the voltage at which luminance saturates, a given fractional change in Vₑ produces a smaller fractional change in L, so the relative humidity response should shrink at high drive. In D1 the relative 30 → 90% RH response is 13.6–14.6% between 300 and 1000 Vpp and falls to 6.3% at 1200 Vpp and 3.8% at 1400 Vpp.

## Measurement protocol

| Item | As stated in the manuscript |
|------|-----------------------------|
| Drive | Function generator (Tektronix AFG3102) and high-voltage amplifier (Trek 609E-6), sinusoidal, 1 kHz |
| Luminance | Luminance meter (Konica Minolta LS-150), 500 mm from the device, measurement spot about 10 mm diameter, dark room. The spot covers several electrode gaps, so the reported luminance is a spatial average over bright regions near the electrode edges and darker regions between them |
| Humidity | Temperature–humidity chamber (Espec SH-242), reference hygrometer (Vaisala HMP110), 25 °C |
| Voltage sweep | 300 to 1400 Vpp at 30% and at 90% RH |
| Humidity sweep | 30% → 90% → 30% RH in 5-point steps at 800 Vpp; 5 min per point; the 90% point additionally equilibrated 30 min before the final reading |
| Transient | Equilibrate 30 min at the starting RH, transfer by hand within about 5–8 s to a second chamber at the target RH; t = 0 at the moment of transfer; luminance recorded for 120 s |
| Bending | 1400 Vpp, radii 3–30 mm in situ and after release; 500 cycles at 10 mm radius; luminance and four-point sheet resistance at intervals; retention relative to the flat device at 1400 Vpp |
| Thickness | Stylus profilometer (Bruker Dektak XT) |

## Definitions

- **Relative luminance change:** 100 × (L₉₀ − L₃₀) / L₃₀.
- **Hysteresis:** the largest difference between the increasing and decreasing branches divided by the luminance span.
- **t90:** time at which the luminance has covered 90% of the change between the 30% and 90% RH levels (1021 and 1550 cd/m²), by linear interpolation between recorded points.
- **Nominal outer-surface strain in bending:** t/(2R), with t the total stack thickness (about 190 µm) and R the bending radius, assuming a neutral axis at mid-thickness. At R = 10 mm this is 0.95%.

## How the humidity response depends on equilibration time

At 800 Vpp the voltage sweep and the humidity sweep both recorded 1021 cd/m² at 30% RH, but at 90% RH the voltage sweep gave 1160 cd/m² (+13.6%) and the humidity sweep gave 1550 cd/m² (+51.8%). The runs were done on different days, and the humidity-sweep end point was read after an additional 30 min at 90% RH, while the voltage-sweep reading had no such equilibration. The difference is attributed to the different dwell times. The 51.8% figure is therefore the near-equilibrium response of D1, not a calibration.

## What is and is not in this repository

In: the summary values, fabrication parameters, and (when present) the appendix tables of the manuscript with a script that recomputes every reported metric from them. Not in: spectra, transmittance data, impedance measurements, or data from other devices; none of these were measured for the manuscript.
