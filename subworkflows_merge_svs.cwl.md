
Documentation for merge_svs.cwl
===============================


**This page is auto-generated. Do not edit.**
# Overview


Merge, annotate, and generate a TSV for SVs
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|cohort_name|||string?||
|estimate_sv_distance|||boolean||
|genome_build|||string||
|max_distance_to_merge|||int||
|minimum_sv_calls|||int||
|minimum_sv_size|||int||
|same_strand|||boolean||
|same_type|||boolean||
|snps_vcf|||File?||
|sv_vcfs|||File[]||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bcftools_merged_sv_vcf|||File||
|bcftools_merged_annotated_tsv|||File||
|bcftools_merged_filtered_annotated_tsv|||File||
|survivor_merged_sv_vcf|||File||
|survivor_merged_annotated_tsv|||File||

# Steps

|Name|CWL Run|
| :--- | :--- |
|survivor_merge_sv_vcfs|[tools/survivor.cwl](https://github.com/genome/analysis-workflows/wiki/tools_survivor.cwl)|
|survivor_annotate_variants|[tools/annotsv.cwl](https://github.com/genome/analysis-workflows/wiki/tools_annotsv.cwl)|
|survivor_bgzip_merged_sv_vcf|[tools/bgzip.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bgzip.cwl)|
|bcftools_merge_sv_vcfs|[tools/bcftools_merge.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bcftools_merge.cwl)|
|bcftools_annotate_variants|[tools/annotsv.cwl](https://github.com/genome/analysis-workflows/wiki/tools_annotsv.cwl)|
|bcftools_annotsv_filter|[tools/annotsv_filter.cwl](https://github.com/genome/analysis-workflows/wiki/tools_annotsv_filter.cwl)|
|bcftools_bgzip_merged_sv_vcf|[tools/bgzip.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bgzip.cwl)|
