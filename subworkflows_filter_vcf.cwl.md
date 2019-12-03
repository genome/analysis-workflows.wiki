
Documentation for filter_vcf.cwl
================================


**This page is auto-generated. Do not edit.**
# Overview


Apply filters to VCF file
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|vcf|||File|['.tbi']|
|filter_mapq0_threshold|||float||
|filter_gnomADe_maximum_population_allele_frequency|||float||
|gnomad_field_name|||string||
|tumor_bam|||File|['.bai']|
|do_cle_vcf_filter|||boolean||
|filter_somatic_llr_threshold|||float||
|reference|||['string', 'File']|['.fai', '^.dict']|
|filter_minimum_depth|||int||
|tumor_sample_name|||string||
|normal_sample_name|||string||
|known_variants||Previously discovered variants to be flagged in this workflow's output vcf|File?|['.tbi']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|filtered_vcf|||File||
