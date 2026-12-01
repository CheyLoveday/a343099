# Build the paper PDF

[A343099.md](A343099.md) is the editable publication source.
[A343099.pdf](A343099.pdf) is generated from it. Build from the repository
root with Pandoc 3.9.0.2 and Tectonic 0.16.9 with the TeX bundle cached. The
fixed source-date epoch makes the PDF build reproducible.

```sh
env SOURCE_DATE_EPOCH=1796083200 pandoc --from=markdown \
  --pdf-engine=tectonic --pdf-engine-opt=--only-cached \
  --metadata='author=Chey G. A. Loveday' \
  --metadata='title-meta=Three distinct odd squares through a single-circle prime bound' \
  -V papersize:a4 -V geometry:margin=22mm -V colorlinks=true -V urlcolor:MidnightBlue \
  -o paper/A343099.pdf paper/A343099.md
```

Check the generated file against [SHA256SUMS](../SHA256SUMS). The classical
examples have their own [numerical replay](../certificates/structural-audit/README.md).
