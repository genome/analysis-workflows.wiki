
Documentation for immuno.cwl
============================


**This page is auto-generated. Do not edit.**
# Overview


Immunotherapy Workflow
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference_index|||File|['.1.ht2', '.2.ht2', '.3.ht2', '.4.ht2', '.5.ht2', '.6.ht2', '.7.ht2', '.8.ht2']|
|reference_annotation|||File||
|rna_bams|||File[]||
|rna_readgroups|||string[]||
|read_group_fields|||{'type': 'array', 'items': {'type': 'array', 'items': 'string'}}||
|sample_name|||string||
|trimming_adapters|||File||
|trimming_adapter_trim_end|||string||
|trimming_adapter_min_overlap|||int||
|trimming_max_uncalled|||int||
|trimming_min_readlength|||int||
|kallisto_index|||File||
|gene_transcript_lookup_table|||File||
|strand|||['null', {'type': 'enum', 'symbols': ['first', 'second', 'unstranded']}]||
|refFlat|||File||
|ribosomal_intervals|||File?||
|reference|||['string', 'File']|['.fai', '^.dict', '.amb', '.ann', '.bwt', '.pac', '.sa']|
|tumor_sequence|||../types/sequence_data.yml#sequence_data[]||
|tumor_name|||string?||
|normal_sequence|||../types/sequence_data.yml#sequence_data[]||
|normal_name|||string?||
|mills|||File|['.tbi']|
|known_indels|||File|['.tbi']|
|dbsnp_vcf|||File|['.tbi']|
|bqsr_intervals|||string[]||
|bait_intervals|||File||
|target_intervals|||File||
|per_base_intervals|||../types/labelled_file.yml#labelled_file[]||
|per_target_intervals|||../types/labelled_file.yml#labelled_file[]||
|summary_intervals|||../types/labelled_file.yml#labelled_file[]||
|omni_vcf|||File|['.tbi']|
|picard_metric_accumulation_level|||string||
|qc_minimum_mapping_quality|||int?||
|qc_minimum_base_quality|||int?||
|interval_list|||File||
|cosmic_vcf|||File?|['.tbi']|
|panel_of_normals_vcf|||File?|['.tbi']|
|strelka_cpu_reserved|||int?||
|mutect_scatter_count|||int||
|mutect_artifact_detection_mode|||boolean||
|mutect_max_alt_allele_in_normal_fraction|||float?||
|mutect_max_alt_alleles_in_normal_count|||int?||
|varscan_strand_filter|||int?||
|varscan_min_coverage|||int?||
|varscan_min_var_freq|||float?||
|varscan_p_value|||float?||
|varscan_max_normal_freq|||float?||
|pindel_insert_size|||int||
|docm_vcf|||File|['.tbi']|
|filter_docm_variants|||boolean?||
|vep_cache_dir|||['string', 'Directory']||
|vep_ensembl_assembly||genome assembly to use in vep. Examples: GRCh38 or GRCm38|string||
|vep_ensembl_version||ensembl version - Must be present in the cache directory. Example: 95|string||
|vep_ensembl_species||ensembl species - Must be present in the cache directory. Examples: homo_sapiens or mus_musculus|string||
|synonyms_file|||File?||
|annotate_coding_only|||boolean?||
|vep_pick|||['null', {'type': 'enum', 'symbols': ['pick', 'flag_pick', 'pick_allele', 'per_gene', 'pick_allele_gene', 'flag_pick_allele', 'flag_pick_allele_gene']}]||
|cle_vcf_filter|||boolean||
|variants_to_table_fields|||string[]||
|variants_to_table_genotype_fields|||string[]||
|vep_to_table_fields|||string[]||
|vep_custom_annotations||custom type, check types directory for input format|../types/vep_custom_annotation.yml#vep_custom_annotation[]||
|manta_call_regions|||File?|['.tbi']|
|manta_non_wgs|||boolean?||
|manta_output_contigs|||boolean?||
|somalier_vcf|||File||
|known_variants||Previously discovered variants to be flagged in this pipelines's output vcf|File?|['.tbi']|
|emit_reference_confidence|||{'type': 'enum', 'symbols': ['NONE', 'BP_RESOLUTION', 'GVCF']}||
|gvcf_gq_bands|||string[]||
|gatk_haplotypecaller_intervals|||{'type': 'array', 'items': {'type': 'array', 'items': 'string'}}||
|optitype_name|||string?||
|reference_dict|||File||
|clinical_calls||Clinical HLA typing results; element format: HLA-X*01:02[/HLA-X...]|string[]?||
|readcount_minimum_base_quality|||int?||
|readcount_minimum_mapping_quality|||int?||
|prediction_algorithms|||string[]||
|epitope_lengths|||int[]?||
|binding_threshold|||int?||
|allele_specific_binding_thresholds|||boolean?||
|minimum_fold_change|||float?||
|peptide_sequence_length|||int?||
|top_score_metric|||['null', {'type': 'enum', 'symbols': ['lowest', 'median']}]||
|additional_report_columns|||['null', {'type': 'enum', 'symbols': ['sample_name']}]||
|fasta_size|||int?||
|downstream_sequence_length|||string?||
|exclude_nas|||boolean?||
|phased_proximal_variants_vcf|||File?|['.tbi']|
|maximum_transcript_support_level|||['null', {'type': 'enum', 'symbols': ['1', '2', '3', '4', '5']}]||
|normal_cov|||int?||
|tdna_cov|||int?||
|trna_cov|||int?||
|normal_vaf|||float?||
|tdna_vaf|||float?||
|trna_vaf|||float?||
|expn_val|||float?||
|net_chop_method|||['null', {'type': 'enum', 'symbols': ['cterm', '20s']}]||
|net_chop_threshold|||float?||
|netmhc_stab|||boolean?||
|pvacseq_threads|||int?||
|tumor_sample_name|||string||
|normal_sample_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|final_bam|||File|['.bai']|
|stringtie_transcript_gtf|||File||
|stringtie_gene_expression_tsv|||File||
|transcript_abundance_tsv|||File||
|transcript_abundance_h5|||File||
|gene_abundance|||File||
|metrics|||File||
|chart|||File?||
|tumor_cram|||File||
|tumor_mark_duplicates_metrics|||File||
|tumor_insert_size_metrics|||File||
|tumor_alignment_summary_metrics|||File||
|tumor_hs_metrics|||File||
|tumor_per_target_coverage_metrics|||File[]||
|tumor_per_target_hs_metrics|||File[]||
|tumor_per_base_coverage_metrics|||File[]||
|tumor_per_base_hs_metrics|||File[]||
|tumor_summary_hs_metrics|||File[]||
|tumor_flagstats|||File||
|tumor_verify_bam_id_metrics|||File||
|tumor_verify_bam_id_depth|||File||
|normal_cram|||File||
|normal_mark_duplicates_metrics|||File||
|normal_insert_size_metrics|||File||
|normal_alignment_summary_metrics|||File||
|normal_hs_metrics|||File||
|normal_per_target_coverage_metrics|||File[]||
|normal_per_target_hs_metrics|||File[]||
|normal_per_base_coverage_metrics|||File[]||
|normal_per_base_hs_metrics|||File[]||
|normal_summary_hs_metrics|||File[]||
|normal_flagstats|||File||
|normal_verify_bam_id_metrics|||File||
|normal_verify_bam_id_depth|||File||
|mutect_unfiltered_vcf|||File|['.tbi']|
|mutect_filtered_vcf|||File|['.tbi']|
|strelka_unfiltered_vcf|||File|['.tbi']|
|strelka_filtered_vcf|||File|['.tbi']|
|varscan_unfiltered_vcf|||File|['.tbi']|
|varscan_filtered_vcf|||File|['.tbi']|
|pindel_unfiltered_vcf|||File|['.tbi']|
|pindel_filtered_vcf|||File|['.tbi']|
|docm_filtered_vcf|||File|['.tbi']|
|somatic_final_vcf|||File|['.tbi']|
|final_filtered_vcf|||File|['.tbi']|
|final_tsv|||File||
|somatic_vep_summary|||File||
|tumor_snv_bam_readcount_tsv|||File||
|tumor_indel_bam_readcount_tsv|||File||
|normal_snv_bam_readcount_tsv|||File||
|normal_indel_bam_readcount_tsv|||File||
|intervals_antitarget|||File?||
|intervals_target|||File?||
|normal_antitarget_coverage|||File||
|normal_target_coverage|||File||
|reference_coverage|||File?||
|cn_diagram|||File?||
|cn_scatter_plot|||File?||
|tumor_antitarget_coverage|||File||
|tumor_target_coverage|||File||
|tumor_bin_level_ratios|||File||
|tumor_segmented_ratios|||File||
|diploid_variants|||File?|['.tbi']|
|somatic_variants|||File?|['.tbi']|
|all_candidates|||File|['.tbi']|
|small_candidates|||File|['.tbi']|
|tumor_only_variants|||File?|['.tbi']|
|somalier_concordance_metrics|||File||
|somalier_concordance_statistics|||File||
|cram|||File||
|mark_duplicates_metrics|||File||
|insert_size_metrics|||File||
|insert_size_histogram|||File||
|alignment_summary_metrics|||File||
|hs_metrics|||File||
|per_target_coverage_metrics|||File[]||
|per_target_hs_metrics|||File[]||
|per_base_coverage_metrics|||File[]||
|per_base_hs_metrics|||File[]||
|summary_hs_metrics|||File[]||
|flagstats|||File||
|verify_bam_id_metrics|||File||
|verify_bam_id_depth|||File||
|gvcf|||File[]||
|germline_final_vcf|||File|['.tbi']|
|germline_filtered_vcf|||File|['.tbi']|
|germline_vep_summary|||File||
|optitype_tsv|||File||
|optitype_plot|||File||
|phased_vcf|||File|['.tbi']|
|allele_string|||string[]||
|consensus_alleles|||string[]||
|hla_call_files|||Directory||
|annotated_vcf|||File||
|annotated_tsv|||File||
|mhc_i_all_epitopes|||File?||
|mhc_i_filtered_epitopes|||File?||
|mhc_i_ranked_epitopes|||File?||
|mhc_ii_all_epitopes|||File?||
|mhc_ii_filtered_epitopes|||File?||
|mhc_ii_ranked_epitopes|||File?||
|combined_all_epitopes|||File?||
|combined_filtered_epitopes|||File?||
|combined_ranked_epitopes|||File?||

# Steps

|Name|CWL Run|
| :--- | :--- |
|rnaseq|[pipelines/rnaseq.cwl](https://github.com/genome/analysis-workflows/wiki/pipelines_rnaseq.cwl)|
|somatic|[pipelines/somatic_exome.cwl](https://github.com/genome/analysis-workflows/wiki/pipelines_somatic_exome.cwl)|
|germline|[pipelines/germline_exome_hla_typing.cwl](https://github.com/genome/analysis-workflows/wiki/pipelines_germline_exome_hla_typing.cwl)|
|phase_vcf|[subworkflows/phase_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_phase_vcf.cwl)|
|extract_alleles|[tools/extract_hla_alleles.cwl](https://github.com/genome/analysis-workflows/wiki/tools_extract_hla_alleles.cwl)|
|hla_consensus|[tools/hla_consensus.cwl](https://github.com/genome/analysis-workflows/wiki/tools_hla_consensus.cwl)|
|pvacseq|[subworkflows/pvacseq.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_pvacseq.cwl)|
