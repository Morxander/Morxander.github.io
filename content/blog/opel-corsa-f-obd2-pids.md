---
title: "Custom OBD2 PIDs for Opel Corsa F (2020, 1.2 Turbo Automatic)"
date: "2026-12-16T00:00:00+01:00"
slug: opel-corsa-f-obd2-pids
description: "Custom OBD2 PIDs for fuel level and odometer on a 2020 Opel Corsa F 1.2 Turbo Automatic, with formulas and Home Assistant notes."
tags:
  - OBD2
  - Home Assistant
  - Opel
  - Vauxhall
  - Corsa
---

I've been working on integrating my Opel Corsa with Home Assistant (more on that in a future post), but the standard OBD2 PIDs didn't work for some of the data I wanted to collect, such as the fuel level and odometer. After some research and trial and error, I managed to get the following custom PIDs working. I'm sharing them here in case someone with the same car is looking for them.

| PID | UDS request | TX CAN ID | RX CAN ID | Formula | Unit |
| --- | --- | --- | --- | --- | --- |
| Fuel level (litres) | `22D4DC` | `0x6A8` | `0x688` | `A * 0.5` | L |
| Odometer | `22D802` | `0x6A9` | `0x689` | `A * 65536 + B * 256 + C` | km |

A, B and C represent successive data bytes after the UDS response service ID and DID.

PSA-RE confirms DID `D4DC` is an unsigned byte scaled at 0.5 L. Vauxhall lists a 44 L tank for the 1.2 Turbo in its [2020 specification guide](https://www.vauxhall.co.uk/content/dam/vauxhall/Home/e-brochures/range/cars/20my/brochures/21_January_2020.pdf#page=29), matching my post-refuelling reading. This is the vehicle-reported level, not necessarily the exact fuel remaining.

In Home Assistant, calculate percentage as `(fuel_level / 44) * 100` from the litre reading, avoiding a second OBD2 request. While driving, my readings varied from 8.5 to 12 L in 55 seconds. A rolling 60-second median can reduce these fluctuations while preserving the raw readings.

I wouldn't have been able to find these without the help of AI and the great work done by the contributors of [PSA-RE](https://github.com/prototux/PSA-RE).

Sorry to anyone using miles and gallons, I'll leave the conversion as homework. 😄

Hopefully, this saves someone a few hours of research and trial and error!
