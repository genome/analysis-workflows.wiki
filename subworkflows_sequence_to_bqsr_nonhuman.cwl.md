
Documentation for sequence_to_bqsr_nonhuman.cwl
===============================================


**This page is auto-generated. Do not edit.**
# Overview


Alignment without BQSR
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|unaligned|||../types/sequence_data.yml#sequence_data[]||
|reference|||['string', 'File']|['.fai', '^.dict', '.amb', '.ann', '.bwt', '.pac', '.sa']|
|trimming|||['../types/trimming_options.yml#trimming_options', 'null']||
|final_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|final_bam|||File|['.bai', '^.bai']|
|mark_duplicates_metrics_file|||File||

# Steps

|Name|CWL Run|
| :--- | :--- |
|align|[subworkflows/sequence_align_and_tag_adapter.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_sequence_align_and_tag_adapter.cwl)|
|merge|[tools/merge_bams_samtools.cwl](https://github.com/genome/analysis-workflows/wiki/tools_merge_bams_samtools.cwl)|
|name_sort|[tools/name_sort.cwl](https://github.com/genome/analysis-workflows/wiki/tools_name_sort.cwl)|
|mark_duplicates_and_sort|[tools/mark_duplicates_and_sort.cwl](https://github.com/genome/analysis-workflows/wiki/tools_mark_duplicates_and_sort.cwl)|
|index_bam|[tools/index_bam.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_bam.cwl)|
