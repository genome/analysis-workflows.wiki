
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
|bqsr_known_sites||One or more databases of known polymorphic sites used to exclude regions around known polymorphisms from analysis.|File[]|['.tbi']|
|downsample_probability|||float||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File|['.bai', '^.bai']|
|mark_duplicates_metrics_file|||File||

# Steps

|Name|CWL Run|
| :--- | :--- |
|downsample|[tools/downsample.cwl](https://github.com/genome/analysis-workflows/wiki/tools_downsample.cwl)|
|align_workflow|[subworkflows/bam_to_bqsr.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_bam_to_bqsr.cwl)|
