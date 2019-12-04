
Documentation for trim_fastq.cwl
================================


**This page is auto-generated. Do not edit.**
# Overview


Trim FASTQ (flexbar)
# Docker Requirement


mgibio/bisulfite:v1.4
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|adapters|||File||
|adapter_trim_end|||string||
|adapter_min_overlap|||int||
|max_uncalled|||int||
|min_readlength|||int||
|reads1|||File||
|reads2|||File||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|fastq1|||File||
|fastq2|||File||
|fastqs|||File[]||
