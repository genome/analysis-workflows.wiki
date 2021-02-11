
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

# Steps

|Name|CWL Run|
| :--- | :--- |
|coding_variant_filter|[tools/filter_vcf_coding_variant.cwl](https://github.com/genome/analysis-workflows/wiki/tools_filter_vcf_coding_variant.cwl)|
|gnomad_frequency_filter|[tools/filter_vcf_custom_allele_freq.cwl](https://github.com/genome/analysis-workflows/wiki/tools_filter_vcf_custom_allele_freq.cwl)|
|set_filtered_vcf_name|[tools/staged_rename.cwl](https://github.com/genome/analysis-workflows/wiki/tools_staged_rename.cwl)|
|bgzip_filtered_vcf|[tools/bgzip.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bgzip.cwl)|
|index_filtered_vcf|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
|limit_variants|[tools/select_variants.cwl](https://github.com/genome/analysis-workflows/wiki/tools_select_variants.cwl)|
