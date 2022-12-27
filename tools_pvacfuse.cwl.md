
Documentation for pvacfuse.cwl
==============================


**This page is auto-generated. Do not edit.**
# Overview


run pVACfuse
# Docker Requirement


griffithlab/pvactools:3.1.1
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|input_fusions|||['File', 'Directory']||
|sample_name|||string||
|alleles|||string[]||
|prediction_algorithms|||string[]||
|epitope_lengths_class_i|||int[]?||
|epitope_lengths_class_ii|||int[]?||
|binding_threshold|||int?||
|percentile_threshold|||int?||
|iedb_retries|||int?||
|keep_tmp_files|||boolean?||
|net_chop_method|||['null', {'type': 'enum', 'symbols': ['cterm', '20s']}]||
|netmhc_stab|||boolean?||
|top_score_metric|||['null', {'type': 'enum', 'symbols': ['lowest', 'median']}]||
|net_chop_threshold|||float?||
|run_reference_proteome_similarity|||boolean?||
|blastp_db|||['null', {'type': 'enum', 'symbols': ['refseq_select_prot', 'refseq_protein']}]||
|additional_report_columns|||['null', {'type': 'enum', 'symbols': ['sample_name']}]||
|fasta_size|||int?||
|downstream_sequence_length|||string?||
|exclude_nas|||boolean?||
|n_threads|||int?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|mhc_i_all_epitopes|||File?||
|mhc_i_aggregated_report|||File?||
|mhc_i_filtered_epitopes|||File?||
|mhc_ii_all_epitopes|||File?||
|mhc_ii_aggregated_report|||File?||
|mhc_ii_filtered_epitopes|||File?||
|combined_all_epitopes|||File?||
|combined_aggregated_report|||File?||
|combined_filtered_epitopes|||File?||
|pvacfuse_predictions|||Directory||
