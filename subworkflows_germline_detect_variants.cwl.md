
Documentation for germline_detect_variants.cwl
==============================================


**This page is auto-generated. Do not edit.**
# Overview


exome alignment and germline variant detection
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|bam|||File|['^.bai']|
|emit_reference_confidence|||{'type': 'enum', 'symbols': ['NONE', 'BP_RESOLUTION', 'GVCF']}||
|gvcf_gq_bands|||string[]||
|intervals|||{'type': 'array', 'items': {'type': 'array', 'items': 'string'}}||
|contamination_fraction|||string?||
|ploidy|||int?||
|vep_cache_dir|||['string', 'Directory']||
|vep_ensembl_assembly||genome assembly to use in vep. Examples: GRCh38 or GRCm38|string||
|vep_ensembl_version||ensembl version - Must be present in the cache directory. Example: 95|string||
|vep_ensembl_species||ensembl species - Must be present in the cache directory. Examples: homo_sapiens or mus_musculus|string||
|vep_plugins|||string[]||
|synonyms_file|||File?||
|annotate_coding_only|||boolean?||
|vep_custom_annotations||custom type, check types directory for input format|../types/vep_custom_annotation.yml#vep_custom_annotation[]||
|limit_variant_intervals|||File||
|variants_to_table_fields|||string[]?||
|variants_to_table_genotype_fields|||string[]?||
|vep_to_table_fields|||string[]?||
|final_tsv_prefix|||string?||
|filter_gnomAD_maximum_population_allele_frequency|||float||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|gvcf|||File[]||
|raw_vcf|||File|['.tbi']|
|final_vcf|||File|['.tbi']|
|filtered_vcf|||File|['.tbi']|
|vep_summary|||File||
|final_tsv|||File||
|filtered_tsv|||File||

# Steps

|Name|CWL Run|
| :--- | :--- |
|haplotype_caller|[subworkflows/gatk_haplotypecaller_iterator.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_gatk_haplotypecaller_iterator.cwl)|
|genotype_gvcfs|[tools/gatk_genotypegvcfs.cwl](https://github.com/genome/analysis-workflows/wiki/tools_gatk_genotypegvcfs.cwl)|
|annotate_variants|[tools/vep.cwl](https://github.com/genome/analysis-workflows/wiki/tools_vep.cwl)|
|bgzip_annotated_vcf|[tools/bgzip.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bgzip.cwl)|
|index_annotated_vcf|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
|filter_vcf|[subworkflows/germline_filter_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_germline_filter_vcf.cwl)|
|filtered_variants_to_table|[tools/variants_to_table.cwl](https://github.com/genome/analysis-workflows/wiki/tools_variants_to_table.cwl)|
|filtered_add_vep_fields_to_table|[tools/add_vep_fields_to_table.cwl](https://github.com/genome/analysis-workflows/wiki/tools_add_vep_fields_to_table.cwl)|
|set_filtered_tsv_name|[tools/staged_rename.cwl](https://github.com/genome/analysis-workflows/wiki/tools_staged_rename.cwl)|
|final_variants_to_table|[tools/variants_to_table.cwl](https://github.com/genome/analysis-workflows/wiki/tools_variants_to_table.cwl)|
|final_add_vep_fields_to_table|[tools/add_vep_fields_to_table.cwl](https://github.com/genome/analysis-workflows/wiki/tools_add_vep_fields_to_table.cwl)|
|set_final_tsv_name|[tools/staged_rename.cwl](https://github.com/genome/analysis-workflows/wiki/tools_staged_rename.cwl)|
