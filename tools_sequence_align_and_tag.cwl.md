
Documentation for sequence_align_and_tag.cwl
============================================


**This page is auto-generated. Do not edit.**
# Overview


align with bwa_mem and tag
# Introduction


Due to workflow runner limitations, use sequence_align_and_tag_adapter.cwl subworkflow to call this
# Docker Requirement


mgibio/alignment_helper-cwl:1.1.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File?||
|fastq1|||File?||
|fastq2|||File?||
|readgroup|||string||
|reference||bwa-indexed reference file|['string', 'File']|['.amb', '.ann', '.bwt', '.pac', '.sa']|
|trimming|||['../types/trimming_options.yml#trimming_options', 'null']||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|aligned_bam|||stdout||
