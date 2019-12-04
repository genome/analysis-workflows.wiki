
Documentation for staged_rename.cwl
===================================


**This page is auto-generated. Do not edit.**
# Overview


Staged Renamer
# Introduction


Renames a file by staging and then `mv`ing it.  A workaround for workflow engines that don't support rename.cwl.  If running in cwltool, use the other one instead.
# Docker Requirement


ubuntu:bionic
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|original|||File||
|name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|replacement|||File||
