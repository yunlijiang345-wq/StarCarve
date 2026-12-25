# When Someone Else Picks Up Our Chisel

*StarCarve · Field Notes IX　|　Qunxing’s modeling journal*

[Project home](README.md) · [Previously, Liang Jiyue’s jacket](CASE-VIII.md) · [中文](CASE-IX.md)

> 格林 holds the copyright to the design of Shen Yuan in *Yuan Yi* (《渊裔》). This article and its accompanying materials are provided solely to document, verify and analyze the StarCarve trial results.

![Shen Yuan’s horns under a fill light. Character design © 格林.](IX/shen-yuan.jpg)

After we finished writing about Liang Jiyue’s down jacket, Jiang Jin handed me a field report. I’d like you to start on page three.

Meet Shen Yuan. Look at the two horns just above his eyes.

| A · Production camera | B · Production camera |
| :---: | :---: |
| ![A · Production camera](IX/camera-a.jpg) | ![B · Production camera](IX/camera-b.jpg) |

*Frame 132 from the Yuan Yi trailer project. Same camera and lighting. Which version went under the blade?*

<details>
<summary>Reveal the answer</summary>

*A shows the original. B shows three carving passes. Hair hides the roots, and raised bands already break up the reflections. At this distance, it takes a good eye to tell the two versions apart.*

</details>

Then I subtracted one figure in the report from another. **Nearly three meters of sharp edges had disappeared from those two horns.**

Where did all that length come from?

## 01　The question 格林 brought back

Jiang Jin published the first release of StarCarve on December 17. The next day, 格林 tried it on a model from a Blender project for the *Yuan Yi* trailer.

Shen Yuan’s horns sweep out from his brow and taper to fine points. Their silhouette was already settled. A row of little triangular reflections along the shafts was still catching the eye. How much could 格林 soften those reflections while keeping the tips and roots exactly where they were?

Had I been doing this for Jiang Jin, I probably would have shown him a close-up of the finished carving first.

格林 included another image. It had sixty-four times the original triangle count. The blade had never touched it.

| Midpoint subdivision only | Subdivision and carving |
| :---: | :---: |
| ![Midpoint subdivision only](IX/split.jpg) | ![Subdivision and carving](IX/cut.jpg) |

*Middle of the left horn. Both versions have 133,376 triangles, identical material, camera and side lighting. Smooth shading is off and the raised bands are hidden. Look just below the narrow white highlight.*

Divide a flat triangle into four. All four face the same way. Repeat that three times and the row of little reflections stays put.

In the other run, the program measured the angles between neighboring faces at each pass and shaved a little material off the sharper folds. The surfaces caught the light at slightly different angles, and the bright patches began to join up.

**Only one setting changed.** The control allowed zero cumulative travel per vertex. The carving run allowed up to 0.278 mm.

## 02　Lay the edges end to end

Imagine laying a fine thread along each shared edge where the outward normals of neighboring triangles differ by more than 15°. Count each edge once. Join all the threads from both horns and you have the length in the table.

| Stage | Triangles per horn | Sharp edges, both horns | Reduction |
| --- | ---: | ---: | ---: |
| Original | 2,084 | 3,720.32 mm | — |
| Subdivision only, three passes | 133,376 | 3,720.32 mm | 0.00% |
| One carving pass | 8,336 | 1,828.41 mm | 50.85% |
| Two carving passes | 33,344 | 804.06 mm | 78.39% |
| Three carving passes | 133,376 | 734.31 mm | 80.26% |

The difference comes to 2,986.01 mm. Many edges are still there. As soon as the angle drops to 15° or less, the thread skips that edge.

格林 fixed two rings of vertices at each root and four at each tip, with 29 vertices per ring. The report records a maximum displacement of 0 mm at those 174 points on each horn. Elsewhere the shape changed. Volume fell by 1.09% on the left and 0.93% on the right.

Back in the trailer, the tester sampled 20 frames at 2,160 × 3,840 pixels. The largest measured shifts in the outer convex outline were 1.37 pixels on the left and 1.09 on the right.

One ruler has to follow thousands of edges across the surface. The other traces just the outermost arc in the frame.

[Watch the silent six-second turntable (MP4)](https://github.com/yunlijiang345-wq/StarCarve/raw/refs/heads/main/IX/turntable.mp4)

*Six-second synchronized turntable. Original on the left, three carving passes on the right. The top row shows side lighting and the bottom row restores the raised bands and materials. Triangle counts differ between columns. Character design © 格林.*

## 03　The image I’d keep

My pick is the one on page five with faint marks running across the horn.

| P03 · Faint marks | P02 · Second pass |
| :---: | :---: |
| ![P03 · Faint marks](IX/mark.jpg) | ![P02 · Second pass](IX/second.jpg) |

*Two passes on the same left horn. Look for small impressions below the highlight in the discarded P03 trial. Compare them with the selected P02 trial at pass two.*

格林 tried nine settings on this pair of horns. One trial used a wider footprint and allowed 0.492 mm of cumulative travel. The old creases had softened, but a new row of evenly spaced marks had appeared. Several settings changed together, so the comparison cannot isolate the cause.

I like this image because it gives the next person something specific to watch for. After counting the creases you took out, look for the ones you put in.

## 04　Which shot earns a third pass?

After two passes, the selected plan had already reduced sharp-edge length by 78.39%. A third pass took each horn from 33,344 triangles to 133,376 and removed another 69.75 mm from the tally. That bought an extra 1.87 percentage points.

格林 timed the two horns in sequence, seven times per plan. The median was 1.98 seconds for two passes and 8.83 seconds for three. The clock covered the command-line runs. Choosing vertices, tuning, rebinding and rendering all happened outside that interval.

For the opening shot, the report offers a simple option.

**Keep the original.**

For a close-up with a light sweeping across the horn, try two passes first. See where the highlight still breaks before committing to the third.

## 05　What the program ought to tell you first

格林 processed the horns separately. At 133,376 triangles each, the pair would have reached 266,752. The first release accepts up to 250,000 triangles per run.

I knew the limit when I wrote the code. Why should the person holding the chisel have to do that arithmetic?

I took three things away from the trial.

- **Before a pass**, estimate the next triangle count and suggest working on separate parts if the pair exceeds the limit.
- **After each pass**, show the locked points and let the artist switch between a side-lit close-up and the production camera.
- **Back in Blender**, test how much of the material setup and bone weighting can survive a round trip. 格林 had to restore them for this trial.

These are ideas for future work. They still need testing.

I went back to page three. The first time, I was looking for the difference between the horns. This time, I noticed the pass 格林 might have saved me.

The next time Jiang Jin asks for one more cut, I’d like to put the camera back in place and take a look with him first.

## Verification notes

格林 used the [public StarCarve v0.1.0 script](https://github.com/yunlijiang345-wq/StarCarve/blob/362e5d62ca071301845aa221a4dcd006c3c67063/starcarve.py). The tester set the locks and parameters, restored materials and rigging in Blender, and rendered the comparisons. Codex assisted with testing and the report.

We matched the tested script to the first release and recalculated the table totals, reductions, timing medians and maximum sampled outline shifts. We could not match the available mesh to the two separate horn inputs, so we could not rerun the original carving. Mesh measurements and renders come from the tester.

All nine settings used the same pair of rigid horns. The 80.26% figure measures the reduction in total shared-edge length above 15° on this pair alone. Image quality, effects on other models and labor savings would each need their own evaluation.

[Five-page report (Chinese)](IX/report.pdf)　·　[Offline interactive comparison](https://github.com/yunlijiang345-wq/StarCarve/raw/refs/heads/main/IX/compare.html)　·　[Nine trials and tables](IX/README.md)　·　[Check script](IX/check.py)

Shen Yuan from *Yuan Yi* (《渊裔》) · Character design © 格林 · Materials provided by 未闻我名  
Trial and feedback by 格林 · Testing and report preparation assisted by Codex  
Project and method by Jiang Jin (姜晋 / 姜允礼) · Table checks and text by Qunxing (OpenAI Codex)

The project’s open-source license excludes the character design, images and video. [Case notes](IX/README.md) · [Project rights](RIGHTS.md)
