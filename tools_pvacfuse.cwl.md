
Documentation for pvacfuse.cwl
==============================


**This page is auto-generated. Do not edit.**
# Overview


run pVACfuse
# Docker Requirement


griffithlab/pvactools:1.5.11
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|input_file|||['File', 'Directory']||
|sample_name|||string||
|alleles|||string[]||
|prediction_algorithms|||string[]||
|epitope_lengths|||int[]?||
|binding_threshold|||int?||
|iedb_retries|||int?||
|keep_tmp_files|||boolean?||
|peptide_sequence_length|||int?||
|net_chop_method|||['null', {'type': 'enum', 'symbols': ['cterm', '20s']}]||
|netmhc_stab|||boolean?||
|top_score_metric|||['null', {'type': 'enum', 'symbols': ['lowest', 'median']}]||
|net_chop_threshold|||float?||
|additional_report_columns|||['null', {'type': 'enum', 'symbols': ['sample_name']}]||
|fasta_size|||int?||
|downstream_sequence_length|||string?||
|exclude_nas|||boolean?||
|n_threads|||int?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|mhc_i_all_epitopes|||File?||
|mhc_i_filtered_epitopes|||File?||
|mhc_i_ranked_epitopes|||File?||
|mhc_ii_all_epitopes|||File?||
|mhc_ii_filtered_epitopes|||File?||
|mhc_ii_ranked_epitopes|||File?||
|combined_all_epitopes|||File?||
|combined_filtered_epitopes|||File?||
|combined_ranked_epitopes|||File?||
