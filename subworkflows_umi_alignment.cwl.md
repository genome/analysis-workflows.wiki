
Documentation for umi_alignment.cwl
===================================


**This page is auto-generated. Do not edit.**
# Overview


umi per-lane alignment subworkflow
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File||
|read_structure|||string[]||
|reference|||['string', 'File']|['.amb', '.ann', '.bwt', '.pac', '.sa']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|aligned_bam|||File|['^.bai']|
|adapter_metrics|||File||
