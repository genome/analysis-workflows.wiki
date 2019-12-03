
Documentation for tumor_only_wgs.cwl
====================================


**This page is auto-generated. Do not edit.**
# Overview


wgs alignment and tumor-only variant detection
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict', '.amb', '.ann', '.bwt', '.pac', '.sa', '.index']|
|sequence|||../types/sequence_data.yml#sequence_data[]||
|mills|||File|['.tbi']|
|known_indels|||File|['.tbi']|
|dbsnp_vcf|||File|['.tbi']|
|omni_vcf|||File|['.tbi']|
|qc_intervals|||File||
|picard_metric_accumulation_level|||string||
|variant_detection_intervals|||File||
|vep_cache_dir|||string||
|vep_ensembl_assembly||genome assembly to use in vep. Examples: GRCh38 or GRCm38|string||
|vep_ensembl_version||ensembl version - Must be present in the cache directory. Example: 95|string||
|vep_ensembl_species||ensembl species - Must be present in the cache directory. Examples: homo_sapiens or mus_musculus|string||
|synonyms_file|||File?||
|vep_pick|||['null', {'type': 'enum', 'symbols': ['pick', 'flag_pick', 'pick_allele', 'per_gene', 'pick_allele_gene', 'flag_pick_allele', 'flag_pick_allele_gene']}]||
|sample_name|||string||
|docm_vcf|||File||
|vep_custom_annotations||custom type, check types directory for input format|../types/vep_custom_annotation.yml#vep_custom_annotation[]||
|readcount_minimum_mapping_quality|||int?||
|readcount_minimum_base_quality|||int?||
|per_base_intervals|||../types/labelled_file.yml#labelled_file[]||
|per_target_intervals|||../types/labelled_file.yml#labelled_file[]||
|summary_intervals|||../types/labelled_file.yml#labelled_file[]||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|cram|||File||
|mark_duplicates_metrics|||File||
|insert_size_metrics|||File||
|insert_size_histogram|||File||
|alignment_summary_metrics|||File||
|gc_bias_metrics|||File||
|gc_bias_metrics_chart|||File||
|gc_bias_metrics_summary|||File||
|wgs_metrics|||File||
|flagstats|||File||
|verify_bam_id_metrics|||File||
|verify_bam_id_depth|||File||
|varscan_vcf|||File|['.tbi']|
|docm_gatk_vcf|||File||
|annotated_vcf|||File|['.tbi']|
|final_vcf|||File|['.tbi']|
|final_tsv|||File||
|vep_summary|||File||
|tumor_snv_bam_readcount_tsv|||File||
|tumor_indel_bam_readcount_tsv|||File||
|per_base_coverage_metrics|||File[]||
|per_base_hs_metrics|||File[]||
|per_target_coverage_metrics|||File[]||
|per_target_hs_metrics|||File[]||
|summary_hs_metrics|||File[]||
