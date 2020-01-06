
Documentation for cram_to_bam.cwl
=================================


**This page is auto-generated. Do not edit.**
# Overview


samtools view cram to bam
# Docker Requirement


mgibio/samtools-cwl:1.0.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|cram|||File|['^.crai']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File||
