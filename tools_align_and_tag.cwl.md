
Documentation for align_and_tag.cwl
===================================


**This page is auto-generated. Do not edit.**
# Overview


align with bwa_mem and tag
# Docker Requirement


mgibio/alignment_helper-cwl:1.0.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File||
|readgroup|||string||
|reference|||['string', 'File']|['.amb', '.ann', '.bwt', '.pac', '.sa']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|aligned_bam|||stdout||
