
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
