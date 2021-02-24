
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

# Steps

|Name|CWL Run|
| :--- | :--- |
|extract_umis|[tools/extract_umis.cwl](https://github.com/genome/analysis-workflows/wiki/tools_extract_umis.cwl)|
|mark_illumina_adapters|[tools/mark_illumina_adapters.cwl](https://github.com/genome/analysis-workflows/wiki/tools_mark_illumina_adapters.cwl)|
|align|[tools/umi_align.cwl](https://github.com/genome/analysis-workflows/wiki/tools_umi_align.cwl)|
