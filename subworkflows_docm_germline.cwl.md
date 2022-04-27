
Documentation for docm_germline.cwl
===================================


**This page is auto-generated. Do not edit.**
# Overview


Detect DoCM variants
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|bam|||File|['^.bai']|
|docm_vcf|||File|['.tbi']|
|interval_list|||File||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|unfiltered_vcf|||File||
|filtered_vcf|||File|['.tbi']|

# Steps

|Name|CWL Run|
| :--- | :--- |
|gatk_haplotypecaller|[tools/docm_gatk_haplotype_caller.cwl](https://github.com/genome/analysis-workflows/wiki/tools_docm_gatk_haplotype_caller.cwl)|
|bgzip|[tools/bgzip.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bgzip.cwl)|
|index|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
|decompose|[tools/vt_decompose.cwl](https://github.com/genome/analysis-workflows/wiki/tools_vt_decompose.cwl)|
|docm_filter|[tools/single_sample_docm_filter.cwl](https://github.com/genome/analysis-workflows/wiki/tools_single_sample_docm_filter.cwl)|
|bgzip2|[tools/bgzip.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bgzip.cwl)|
|index2|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
