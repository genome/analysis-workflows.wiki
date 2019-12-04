
Documentation for docm_cle.cwl
==============================


**This page is auto-generated. Do not edit.**
# Overview


Detect Docm variants
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|tumor_bam|||File|['^.bai']|
|normal_bam|||File|['^.bai']|
|docm_vcf|||File|['.tbi']|
|interval_list|||File||
|filter_docm_variants|||boolean||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|docm_variants_vcf|||File|['.tbi']|

# Steps

|Name|CWL Run|
| :--- | :--- |
|GATK_haplotype_caller|[tools/docm_gatk_haplotype_caller.cwl](https://github.com/genome/analysis-workflows/wiki/tools_docm_gatk_haplotype_caller.cwl)|
|bgzip|[tools/bgzip.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bgzip.cwl)|
|index|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
|decompose|[tools/vt_decompose.cwl](https://github.com/genome/analysis-workflows/wiki/tools_vt_decompose.cwl)|
|docm_filter|[tools/filter_vcf_docm.cwl](https://github.com/genome/analysis-workflows/wiki/tools_filter_vcf_docm.cwl)|
|bgzip2|[tools/bgzip.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bgzip.cwl)|
|index2|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
