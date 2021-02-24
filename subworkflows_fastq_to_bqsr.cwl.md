
Documentation for fastq_to_bqsr.cwl
===================================


**This page is auto-generated. Do not edit.**
# Overview


FASTQ to BQSR
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|fastq_1s|||File[]||
|fastq_2s|||File[]||
|readgroups|||string[]||
|bqsr_known_sites||One or more databases of known polymorphic sites used to exclude regions around known polymorphisms from analysis.|File[]|['.tbi']|
|bqsr_intervals|||string[]?||
|reference|||string||
|final_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|final_bam|||File|['.bai', '^.bai']|
|mark_duplicates_metrics_file|||File||

# Steps

|Name|CWL Run|
| :--- | :--- |
|align|[tools/fastq_align_and_tag.cwl](https://github.com/genome/analysis-workflows/wiki/tools_fastq_align_and_tag.cwl)|
|merge|[tools/merge_bams_samtools.cwl](https://github.com/genome/analysis-workflows/wiki/tools_merge_bams_samtools.cwl)|
|name_sort|[tools/name_sort.cwl](https://github.com/genome/analysis-workflows/wiki/tools_name_sort.cwl)|
|mark_duplicates_and_sort|[tools/mark_duplicates_and_sort.cwl](https://github.com/genome/analysis-workflows/wiki/tools_mark_duplicates_and_sort.cwl)|
|bqsr|[tools/bqsr.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bqsr.cwl)|
|apply_bqsr|[tools/apply_bqsr.cwl](https://github.com/genome/analysis-workflows/wiki/tools_apply_bqsr.cwl)|
|index_bam|[tools/index_bam.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_bam.cwl)|
