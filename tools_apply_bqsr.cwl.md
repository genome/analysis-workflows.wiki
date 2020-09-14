
Documentation for apply_bqsr.cwl
================================


**This page is auto-generated. Do not edit.**
# Overview


apply BQSR
# Docker Requirement


broadinstitute/gatk:4.1.8.1
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|bam|||File|['.bai']|
|bqsr_table|||File||
|output_name|||string?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bqsr_bam|||File|['^.bai']|
