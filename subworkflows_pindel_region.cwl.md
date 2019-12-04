
Documentation for pindel_region.cwl
===================================


**This page is auto-generated. Do not edit.**
# Overview


Run pindel on provided region
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||string||
|tumor_bam|||File|['^.bai']|
|normal_bam|||File|['^.bai']|
|region_file|||File||
|insert_size|||int||
|ref_name|||string?||
|output_name|||string?||
|tumor_sample_name|||string||
|normal_sample_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|pindel_region_vcf|||File|['.tbi']|

# Steps

|Name|CWL Run|
| :--- | :--- |
|pindel_region|[tools/pindel.cwl](https://github.com/genome/analysis-workflows/wiki/tools_pindel.cwl)|
|cat|[tools/cat_out.cwl](https://github.com/genome/analysis-workflows/wiki/tools_cat_out.cwl)|
|pindel2vcf|[tools/pindel2vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_pindel2vcf.cwl)|
|fix_vcf_header|[tools/fix_vcf_header.cwl](https://github.com/genome/analysis-workflows/wiki/tools_fix_vcf_header.cwl)|
|remove_end_tags|[tools/remove_end_tags.cwl](https://github.com/genome/analysis-workflows/wiki/tools_remove_end_tags.cwl)|
|index|[tools/index_vcf.cwl](https://github.com/genome/analysis-workflows/wiki/tools_index_vcf.cwl)|
