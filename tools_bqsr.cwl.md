
Documentation for bqsr.cwl
==========================


**This page is auto-generated. Do not edit.**
# Overview


create BQSR table
# Docker Requirement


mgibio/gatk-cwl:3.6.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|bam|||File|['.bai']|
|known_sites|||{'type': 'array', 'items': 'File', 'inputBinding': {'prefix': '-knownSites', 'position': 4}}|['.tbi']|
|intervals|||{'type': 'array', 'items': 'string', 'inputBinding': {'prefix': '-L'}}||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bqsr_table|||File||
