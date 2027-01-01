![Cheng Zeng — AI Infrastructure and Systems](assets/banner.svg)

**曾诚 · Cheng Zeng**  

Software Engineering undergraduate at South China University of Technology  
**AI systems · Performance engineering · Open source**

I study how hardware and software choices affect throughput and latency, from CPU kernels to LLM serving on Ascend NPUs.

## Selected work

### [LLM serving on Ascend](https://github.com/52Xayah/vllm-ascend-serving-lab)

I built deployment scripts and compared standard decoding with DSpark for Qwen3-4B on one Ascend 910. Across 16 runs at concurrency limits of 1, 4, 8 and 16, DSpark increased output throughput by **77.7–90.3%** but also increased p95 time to first token.

![Output throughput by concurrency limit](assets/throughput.svg)

At concurrency 8, throughput rose from **172 to 328 tokens/s** while p95 time to first token rose from **192 to 216 ms**.

[Experiment & reproduction steps](https://github.com/52Xayah/vllm-ascend-serving-lab/blob/main/docs/experiments/2026-11-23-dspark-a3/README.md) · [Per-run data](https://github.com/52Xayah/vllm-ascend-serving-lab/blob/main/docs/experiments/2026-11-23-dspark-a3/trials-rounded.csv)

### [Apache SkyWalking · #14622](https://github.com/apache/skywalking/pull/14622) · Merged

I fixed a LogQL compatibility issue that prevented queries from using log tags such as `http.status_code`. The API now exposes `http_status_code` and maps it back to the original key for queries. I handled label collisions and added regression tests.

[Original issue](https://github.com/apache/skywalking/issues/14585) · [Code and tests](https://github.com/apache/skywalking/pull/14622/files)

## Open source

<!-- prs:start -->
**[1 merged](https://github.com/pulls?q=author%3A52Xayah+is%3Apr+is%3Apublic+-user%3A52Xayah+is%3Amerged)** · [31 open, excluding drafts](https://github.com/pulls?q=author%3A52Xayah+is%3Apr+is%3Apublic+-user%3A52Xayah+is%3Aopen+-is%3Adraft)

Public pull requests outside my own repositories. Recently updated merges:

- [apache/skywalking #14622](https://github.com/apache/skywalking/pull/14622)
<!-- prs:end -->

## More projects

| Project | What I explored |
| --- | --- |
| [Triton-Ascend kernels](https://github.com/52Xayah/triton-ascend-kernels) | Tiling, numerical stability and autotuning for vector addition, softmax and matrix multiplication on Ascend A2 |
| [CPU matrix multiplication](https://github.com/52Xayah/CPU-Matrix-Multiplication-Optimization) | Cache blocking, packing and an AVX 4×16 microkernel with OpenMP |
| [Parallel radix sort](https://github.com/52Xayah/parallel-radix-sort-optimization) | How thread affinity, NUMA placement and bucket buffering affect sorting performance |
| [Research Agent](https://github.com/52Xayah/research-agent) | Resumable tool execution with SQLite checkpoints and page-level citations for PDF reports |
