# A lake, read from space  (2:42, silent)

**The turn:** A change of satellite can look like a change in the lake, until the satellites are put on one scale.

**The world:** One invented lake district, 11.5 km across, on a 30 m grid, so one grid cell is one Landsat pixel. Every hollow is filled with water to its lip. Each lake's point is measured from its outline, and every pass from 1982 to 2026 is simulated pixel by pixel: cloud, cloud shadow, ice, hill shadow, shore, haze, glint.

**The dial:** which scale the readings are on, each satellite's own or handed off. With it: the band, the lake, and a fresh pass.

**Look:** lakemap. **Meanings:** blue = water; orange = what lakeSR reads and keeps, on one common scale (the turn); purple = a reading still on its own satellite's scale. Grey = dropped.

| Time (s) | In the world | Panel | Line | Smaller line |
|---|---|---|---|---|
| 0–8 | The district turns, lakes of every size on it | - | 1,102,446 lakes, read from space. | That is lakeSR. This lake district is invented, to show how it works. |
| 8–17 | Lakes under 10 hectares fade out, then come back | Two bars: 56,792 and 1,102,446 lakes | It goes down to very small lakes. | One hectare, about two football fields. LimnoSat-US, before it, stopped at ten. |
| 17–27 | A satellite crosses twice, reading a strip as it goes | The years each satellite is used | The pictures go back to 1982. | They come from five Landsat satellites, one after another. Landsat 6 never reached orbit. |
| 27–36 | Dive to one lake; the 30 m grid appears | One pixel: six colors and a temperature | Each picture is a grid of 30-meter pixels. | A pixel holds six colors of light, three of them invisible to us, and a temperature. |
| 36–46 | A circle grows from the lake's middle until it touches shore; a diamond marks the point | Four lake shapes, each with its point | lakeSR reads each lake at one point. | The spot farthest from shore: its pole of inaccessibility. |
| 46–54 | A dashed circle 120 m out, and its 49 pixels | The same | Around it goes a circle, 120 meters out. | About 50 pixels, as far as possible from mud, weeds and beach. |
| 54–63 | Pull back; sampling sites on lakes and streams; the ones Landsat cannot see fade | Three bars: sampled, visible, shared | A second dataset, siteSR, goes where people sample. | 1,291,872 places. A satellite can see water at 421,075 of them. |
| 63–71 | Neighbors slide together into diamonds, dashed circles around the larger groups | The same | Close neighbors share one reading. | Within about 79 meters, on the same water. That leaves 246,112 places to read. |
| 71–80 | Back to the lake with clouds over it; pixels are crossed out, one check at a time | A tally of pixels by check | Then a picture comes in, and not all of it is lake. | Clouds and their shadows go first. Then snow, ice and the shadows of hills. |
| 80–89 | More pixels are crossed out; the rest fill in | The same | Every pixel has to pass as open water. | Shore, plants, haze and sun glint are dropped too. |
| 89–97 | The kept pixels stay lit | The kept pixels and their median, band by band | What is left becomes one number per color. | The median: the middle value of the pixels that passed. |
| 97–107 | The whole district under cloud: diamonds where a lake got a reading, crosses where it did not | Kept and not kept, by satellite | About half of all readings are kept. | 144.6 of 294.0 million. Most of the rest had fewer than 8 good pixels. |
| 107–116 | One lake, the map clear | The record, 1984 to 2026 | String them together, and a lake has a history. | One invented lake, in blue light. Each dot is one pass. |
| 116–126 | The same lake | The same, with the jump marked | In 2013 the lake seems to turn darker. | It didn’t. Landsat 8 arrived, and it reads the same water darker than Landsat 7. |
| 126–136 | Two neighboring paths, the strip they share in grey | Landsat 7 against Landsat 8 | So find lakes that both saw, one day apart. | Neighboring paths overlap. lakeSR has 2,901,579 such pairs for these two satellites. |
| 136–144 | The same | The same, with lakeSR's line | One line through the pairs translates between them. | lakeSR calls this an intermission handoff. |
| 144–154 | The one lake | The record slides onto one scale | Now it is one record. | Without the handoff, a change of satellite looks like a change in the lake. |
| 154–162 | The whole district, every lake with its point | The record | Water is still hard to read from space. | It is dark, and the correction for air was built for land. So check hard, and always hand off. |
| after | Every control is live | The chosen lake's record, and what this pass saw there | Your turn. | Tap a lake to read it. Change the band or the scale. Send another pass over. |

Eight chapters (Lakes, Satellites, One point, Field sites, Pixels, Records, Handoff, Using it) can be opened from the row under the buttons. Each has a page in **Details** with the rest of what the book says on that subject.
