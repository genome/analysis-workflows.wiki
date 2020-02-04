
Documentation for strelka.cwl
=============================


**This page is auto-generated. Do not edit.**
# Overview


strelka 2.9.9
# Docker Requirement


mgibio/strelka-cwl:2.9.9
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|tumor_bam|||File|['.bai', '^.bai']|
|normal_bam|||File|['.bai', '^.bai']|
|reference|||['string', 'File']|['.fai', '^.dict']|
|exome_mode|||boolean||
|cpu_reserved|||int?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|indels|||File||
|snvs|||File||
