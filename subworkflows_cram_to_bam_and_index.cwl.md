
Documentation for cram_to_bam_and_index.cwl
===========================================


**This page is auto-generated. Do not edit.**
# Overview


cram_to_bam workflow
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|cram|||File|['^.crai']|
|reference|||['string', 'File']|['.fai', '^.dict']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File|['.bai']|

# Steps

|Name|CWL Run|
| :--- | :--- |
|cram_to_bam|[tools/cram_to_bam.cwl](https://github.com/genome/analysis-workflows/wiki/tools_cram_to_bam.cwl)|
|index_bam|[tools/index_bam.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_bam.cwl)|
