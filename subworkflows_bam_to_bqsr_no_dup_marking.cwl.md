
Documentation for bam_to_bqsr_no_dup_marking.cwl
================================================


**This page is auto-generated. Do not edit.**
# Overview


Unaligned BAM to BQSR and VCF
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bams|||File[]||
|readgroups|||string[]||
|reference|||string||
|bqsr_known_sites||One or more databases of known polymorphic sites used to exclude regions around known polymorphisms from analysis.|File[]|['.tbi']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|final_cram|||File|['.crai', '^.crai']|

# Steps

|Name|CWL Run|
| :--- | :--- |
|align|[subworkflows/align.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_align.cwl)|
|merge|[tools/merge_bams.cwl](https://github.com/genome/analysis-workflows/wiki/tools_merge_bams.cwl)|
|position_sort|[tools/position_sort.cwl](https://github.com/genome/analysis-workflows/wiki/tools_position_sort.cwl)|
|index_bam|[tools/index_bam.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_bam.cwl)|
|bqsr|[tools/bqsr.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bqsr.cwl)|
|apply_bqsr|[tools/apply_bqsr.cwl](https://github.com/genome/analysis-workflows/wiki/tools_apply_bqsr.cwl)|
|bam_to_cram|[tools/bam_to_cram.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bam_to_cram.cwl)|
|index_cram|[tools/index_cram.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_cram.cwl)|
