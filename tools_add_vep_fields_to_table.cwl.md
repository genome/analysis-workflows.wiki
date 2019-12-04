
Documentation for add_vep_fields_to_table.cwl
=============================================


**This page is auto-generated. Do not edit.**
# Overview


add VEP annotation to report
# Docker Requirement


griffithlab/vatools:3.1.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|vcf|||File||
|vep_fields|||{'type': 'array', 'items': 'string'}||
|tsv|||File?||
|prefix|||string?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|annotated_variants_tsv|||File||
