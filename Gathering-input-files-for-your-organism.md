There are dozens of input files needed for these pipelines.  These include things like reference genomes, aligner indices, gene annotations, and known variants.   This guide aims to be a comprehensive walkthrough of where to find those files and/or how to create them. Code snippets are included for both mouse and human, using GRCh38/GRCm38 and Ensembl version 95.  (We welcome contributions of additional species)

If you just want to grab a pre-built blob containing all of these files, visit the links below
(work in progress)

To create them yourself, follow the links below, each labelled with key pipelines for which they're needed (or access all snippets in one large script here:  human   mouse)

(make these pretty colored squares)
* [A] - Alignment
* [G] - Germline variant calling
* [S] - Somatic variant calling (exome/WGS)
* [R] - RNAseq (bulk)
* [B] - Bisulfite
* [C] - Single cell RNAseq

Before running any snippets, make a directory where you'd like this cache to be stored, and set the `BASEDIR` variable to point to it:
```BASEDIR=/path/to/annotation_data_grch38_ens95```

## Reference genome 
#### fasta [A][G][S][R][B]
<details>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<summary>human</summary>
<p>

```python
print("hello world!")
```

</p>
</details>
<details>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<summary>mouse</summary>
<p>

```python
print("hello world!")
```

</p>
</details>

#### fasta index [A][G][S][R][B]
<details><summary>human</summary>
<p>

```python
print("hello world!")
```

</p>
</details>
<details><summary>mouse</summary>
<p>

```python
print("hello world!")
```

</p>
</details>

#### Sequence dictionary

#### Contig lengths

#### bwa-mem index [A][G][S]
<details><summary>human</summary>
<p>

```python
print("hello world!")
```

</p>
</details>
<details><summary>mouse</summary>
<p>

```python
print("hello world!")
```

</p>
</details>



## Known Variants

#### Mills

#### known_indels

#### dbSNP

#### omni vcf

#### DoCM cancer variants

#### Common SNPs for somalier concordance

## Ensembl annotation files

#### VEP cache [R][S][G]
<details><summary>human</summary>
<p>Select the most recent [docker image from your desired ensembl version](https://hub.docker.com/r/ensemblorg/ensembl-vep/tags).  Our current release uses `ensemblorg/ensembl-vep:release_95.0`
Inside that container, run the following (mount the appropriate volumes if needed):

```
mkdir $BASEDIR/VEP_cache
/usr/bin/perl /opt/vep/src/ensembl-vep/INSTALL.pl --CACHEDIR $BASEDIR/VEP_cache --AUTO cf --SPECIES homo_sapiens --ASSEMBLY GRCh38
```

If for some reason the desired cache version and docker image version in use do not match, add `--CACHE_VERSION <version>`
</p>
</details>
<details><summary>mouse</summary>
<p>Select the most recent [docker image from your desired ensembl version](https://hub.docker.com/r/ensemblorg/ensembl-vep/tags).  Our current release uses `ensemblorg/ensembl-vep:release_95.0`
Inside that container, run the following (mount the appropriate volumes if needed):

```
mkdir $BASEDIR/VEP_cache
/usr/bin/perl /opt/vep/src/ensembl-vep/INSTALL.pl --CACHEDIR <temp_dir> --AUTO cf --SPECIES mus_musculus --ASSEMBLY GRCm38
```

If for some reason the desired cache version and docker image version in use do not match, add `--CACHE_VERSION <version>`
</p>
</details>

#### Genes/Transcripts GTF [R]
<details><summary>human</summary>
<p>

```
mkdir -p $BASEDIR/rna_seq_annotation
cd $BASEDIR/rna_seq_annotation
wget ftp://ftp.ensembl.org/pub/release-95/gtf/homo_sapiens/Homo_sapiens.GRCh38.95.gtf.gz
gunzip Homo_sapiens.GRCh38.95.gtf.gz
```

The reference uses "chr" prefixes (chr1, chr2, chr3), while the Ensembl gtf does not (1, 2, 3), so we need to convert the gtf: 

```cd $BASEDIR
wget https://raw.githubusercontent.com/chrisamiller/convertEnsemblGTF/master/convertEnsemblGTF.pl
mv $BASEDIR/rna_seq_annotation/Homo_sapiens.GRCh38.95.gtf $BASEDIR/rna_seq_annotation/Homo_sapiens.GRCh38.95.gtf.orig
perl convertEnsemblGTF.pl $BASEDIR/reference/all_sequences.fa.dict $BASEDIR/VEP_cache/homo_sapiens/95_GRCh38/chr_synonyms.txt 
$BASEDIR/rna_seq_annotation/Homo_sapiens.GRCh38.95.gtf.orig >$BASEDIR/rna_seq_annotation/Homo_sapiens.GRCh38.95.gtf && rm -f $BASEDIR/rna_seq_annotation/Homo_sapiens.GRCh38.95.gtf.orig
```

</p>
</details>
<details><summary>mouse</summary>
<p>

```
mkdir -p $BASEDIR/rna_seq_annotation
wget ftp://ftp.ensembl.org/pub/release-95/gtf/mus_musculus/Mus_musculus.GRCm38.95.gtf.gz -o $BASEDIR/rna_seq_annotation/Mus_musculus.GRCm38.95.gtf.gz
```

</p>
</details>

#### Transcriptome cDNA reference [R]
<details><summary>human</summary>
<p>
Note that we're not going to convert these coordinates from [1,2,3] to [chr1,chr2,chr3], since Kallisto doesn't include coordinates in it's output.  If pseudobams from kallisto are desired, that conversion would need to be done.

```
wget -o $BASEDIR/rna_seq_annotation/Homo_sapiens.GRCh38.cdna.all.fa.gz http://ftp.ensembl.org/pub/release-95/fasta/homo_sapiens/cdna/Homo_sapiens.GRCh38.cdna.all.fa.gz
```

</p>
</details>
<details><summary>mouse</summary>
<p>

```
wget -o $BASEDIR/rna_seq_annotation/Mus_musculus.GRCm38.cdna.all.fa.gz ftp://ftp.ensembl.org/pub/release-95/fasta/mus_musculus/cdna/Mus_musculus.GRCm38.cdna.all.fa.gz
```

</p>
</details>
## Other Transcriptome files

#### STAR-fusion indices [R]

#### Kallisto transcriptome index [R]

#### Kallisto gene translation table [R]

#### Refflat genes [R]

#### Ribosomal genes [R]

#### HISAT Index (for older pipeline versions only) [R]


## Bisulfite specific

#### biscuit index [B]
<details><summary>human</summary>
<p>

```python
print("hello world!")
```

</p>
</details>
<details><summary>mouse</summary>
<p>

```python
print("hello world!")
```

</p>
</details>

#### Illumina adapters [B]

#### QC annotation files [B]


 


