
Documentation for annotsv.cwl
=============================


**This page is auto-generated. Do not edit.**
# Docker Requirement


mgibio/annotsv-cwl:2.1
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|genome_build|||string||
|input_vcf||vcf file to filter|File||
|output_tsv_name||output file name|string?||
|snps_vcf||snps vcf(s) for adding hom/het snp counts found within svs|File[]?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|sv_variants_tsv|||File||
