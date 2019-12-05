
Documentation for clip_overlap.cwl
==================================


**This page is auto-generated. Do not edit.**
# Overview


clip overlapping reads
# Docker Requirement


mgibio/dna-alignment:1.0.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File||
|reference|||['string', 'File']|['.fai', '^.dict']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|clipped_bam|||File|['^.bai']|
