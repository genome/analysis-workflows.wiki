
Documentation for stringtie.cwl
===============================


**This page is auto-generated. Do not edit.**
# Overview


StringTie
# Docker Requirement


mgibio/rnaseq:1.0.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|strand|||['null', {'type': 'enum', 'symbols': ['first', 'second', 'unstranded']}]||
|reference_annotation|||File||
|sample_name|||string||
|bam|||File|['.bai', '^.bai']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|transcript_gtf|||File||
|gene_expression_tsv|||File||
