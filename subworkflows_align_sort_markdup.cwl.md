
Documentation for align_sort_markdup.cwl
========================================


**This page is auto-generated. Do not edit.**
# Overview


Unaligned bam to sorted, markduped bam
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bams|||File[]||
|readgroups|||string[]||
|reference|||['string', 'File']|['.fai', '^.dict', '.amb', '.ann', '.bwt', '.pac', '.sa']|
|final_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|final_bam|||File|['.bai', '^.bai']|
|mark_duplicates_metrics_file|||File||

# Steps

|Name|CWL Run|
| :--- | :--- |
|align|[subworkflows/align.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_align.cwl)|
|merge|[tools/merge_bams_samtools.cwl](https://github.com/genome/analysis-workflows/wiki/tools_merge_bams_samtools.cwl)|
|name_sort|[tools/name_sort.cwl](https://github.com/genome/analysis-workflows/wiki/tools_name_sort.cwl)|
|mark_duplicates_and_sort|[tools/mark_duplicates_and_sort.cwl](https://github.com/genome/analysis-workflows/wiki/tools_mark_duplicates_and_sort.cwl)|
|index_bam|[tools/index_bam.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_bam.cwl)|
