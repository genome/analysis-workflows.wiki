
Documentation for cram_to_bam.cwl
=================================


**This page is auto-generated. Do not edit.**
# Overview


samtools view cram to bam
# Docker Requirement


quay.io/biocontainers/samtools:1.11--h6270b1f_0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|cram|||File|['^.crai']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File||
