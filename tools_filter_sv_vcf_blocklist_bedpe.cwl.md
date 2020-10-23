
Documentation for filter_sv_vcf_blocklist_bedpe.cwl
===================================================


**This page is auto-generated. Do not edit.**
# Docker Requirement


mgibio/basespace_chromoseq:v12
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|input_vcf||vcf file to filter|File||
|blocklist_bedpe||blocklist bedpe file|File?||
|slope||slope(bp) used in bedtools pairtopair|int?||
|output_vcf_basename||output vcf basename|string?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|filtered_sv_vcf|||File|['.tbi']|
