
Documentation for downsampled_alignment.cwl
===========================================


**This page is auto-generated. Do not edit.**
# Overview


downsample unaligned BAM and align
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bams|||File[]||
|readgroups|||string[]||
|reference|||string||
|dbsnp_vcf|||File|['.tbi']|
|mills|||File|['.tbi']|
|known_indels|||File|['.tbi']|
|downsample_probability|||float||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File|['.bai', '^.bai']|
|mark_duplicates_metrics_file|||File||
