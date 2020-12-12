
Documentation for kallisto.cwl
==============================


**This page is auto-generated. Do not edit.**
# Overview


Kallisto: Quant
# Docker Requirement


quay.io/biocontainers/kallisto:0.46.1--h4f7b962_0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|kallisto_index|||File||
|fastqs|||{'type': 'array', 'items': {'type': 'array', 'items': 'File'}}||
|strand|||['null', {'type': 'enum', 'symbols': ['first', 'second', 'unstranded']}]||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|expression_transcript_table|||File||
|expression_transcript_h5|||File||
|fusion_evidence|||File||
