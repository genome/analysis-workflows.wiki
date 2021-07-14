
Documentation for stringtie.cwl
===============================


**This page is auto-generated. Do not edit.**
# Overview


StringTie
# Docker Requirement


quay.io/biocontainers/stringtie:2.1.4--h7e0af3c_0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|strand|||['null', {'type': 'enum', 'symbols': ['first', 'second', 'unstranded']}]||
|reference_annotation|||File||
|sample_name|||string||
|bam|||File||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|transcript_gtf|||File||
|gene_expression_tsv|||File||
