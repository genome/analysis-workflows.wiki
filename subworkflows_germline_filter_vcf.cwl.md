
Documentation for germline_filter_vcf.cwl
=========================================


**This page is auto-generated. Do not edit.**
# Overview


Apply filters to VCF file
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|annotated_vcf|||File||
|filter_gnomAD_maximum_population_allele_frequency|||float||
|gnomad_field_name|||string||
|limit_variant_intervals|||File||
|reference|||['string', 'File']|['.fai', '^.dict']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|filtered_vcf|||File|['.tbi']|
|final_vcf|||File|['.tbi']|
