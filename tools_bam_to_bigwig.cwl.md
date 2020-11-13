
Documentation for bam_to_bigwig.cwl
===================================


**This page is auto-generated. Do not edit.**
# Overview


cgpBigWig Converting BAM to BigWig
# Docker Requirement


quay.io/biocontainers/cgpbigwig:1.4.0--h93d22ca_0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File|['^.bai', '.bai']|
|reference|||['string', 'File']|['.fai', '^.dict']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|outfile|||File||
