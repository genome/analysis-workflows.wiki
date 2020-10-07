
Documentation for pvacseq.cwl
=============================


**This page is auto-generated. Do not edit.**
# Overview


run pVACseq
# Docker Requirement


griffithlab/pvactools:1.5.11
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|input_vcf|||File|['.tbi']|
|sample_name|||string||
|alleles|||string[]||
|prediction_algorithms|||string[]||
|epitope_lengths|||int[]?||
|binding_threshold|||int?||
|allele_specific_binding_thresholds|||boolean?||
|iedb_retries|||int?||
|keep_tmp_files|||boolean?||
|peptide_sequence_length|||int?||
|normal_sample_name|||string?||
|net_chop_method|||['null', {'type': 'enum', 'symbols': ['cterm', '20s']}]||
|netmhc_stab|||boolean?||
|top_score_metric|||['null', {'type': 'enum', 'symbols': ['lowest', 'median']}]||
|net_chop_threshold|||float?||
|additional_report_columns|||['null', {'type': 'enum', 'symbols': ['sample_name']}]||
|fasta_size|||int?||
|downstream_sequence_length|||string?||
|exclude_nas|||boolean?||
|phased_proximal_variants_vcf|||File?|['.tbi']|
|minimum_fold_change|||float?||
|normal_cov|||int?||
|tdna_cov|||int?||
|trna_cov|||int?||
|normal_vaf|||float?||
|tdna_vaf|||float?||
|trna_vaf|||float?||
|expn_val|||float?||
|maximum_transcript_support_level|||['null', {'type': 'enum', 'symbols': ['1', '2', '3', '4', '5']}]||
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
|pvacseq_predictions|||Directory||
