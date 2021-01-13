
Documentation for alignment_wgs_nonhuman.cwl
============================================


**This page is auto-generated. Do not edit.**
# Overview


alignment for nonhuman with qc
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict', '.amb', '.ann', '.bwt', '.pac', '.sa']|
|sequence|sequence: sequencing data and readgroup information|sequence represents the sequencing data as either FASTQs or BAMs with accompanying readgroup information. Note that in the @RG field ID and SM are required. |../types/sequence_data.yml#sequence_data[]||
|trimming|||['../types/trimming_options.yml#trimming_options', 'null']||
|final_name|||string?||
|per_base_intervals|||../types/labelled_file.yml#labelled_file[]||
|per_target_intervals|||../types/labelled_file.yml#labelled_file[]||
|summary_intervals|||../types/labelled_file.yml#labelled_file[]||
|picard_metric_accumulation_level|||string||
|minimum_mapping_quality|||int?||
|minimum_base_quality|||int?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File||
|mark_duplicates_metrics|||File||
|insert_size_metrics|||File||
|insert_size_histogram|||File||
|alignment_summary_metrics|||File||
|wgs_metrics|||File||
|gc_bias_metrics|||File||
|gc_bias_metrics_chart|||File||
|gc_bias_metrics_summary|||File||
|flagstats|||File||
|per_base_coverage_metrics|||File[]||
|per_base_hs_metrics|||File[]||
|per_target_coverage_metrics|||File[]||
|summary_hs_metrics|||File[]||
|per_target_hs_metrics|||File[]||
|bamcoverage_bigwig|||File||

# Steps

|Name|CWL Run|
| :--- | :--- |
|alignment|[subworkflows/sequence_to_bqsr_nonhuman.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_sequence_to_bqsr_nonhuman.cwl)|
|qc|[subworkflows/qc_wgs_nonhuman.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_qc_wgs_nonhuman.cwl)|
