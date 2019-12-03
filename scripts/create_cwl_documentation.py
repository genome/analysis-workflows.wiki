import requests
import yaml
from collections import defaultdict
from mdutils.mdutils import MdUtils
import os

api_url = "https://api.github.com/repos/genome/analysis-workflows/contents/definitions"

filelist = {'pipelines': [], 'subworkflows': []}

for subfolder in ['pipelines', 'subworkflows']:
    url = os.path.join(api_url, subfolder)
    r = requests.get(url)
    content = yaml.load(r.content, Loader=yaml.FullLoader)

    for file_hash in content:
        filename = file_hash['name']
        file_url = file_hash['download_url']
        if not filename.endswith('.cwl'):
            continue

        r = requests.get(file_url)
        content = yaml.load(r.content, Loader=yaml.FullLoader)

        mdFile = MdUtils(file_name=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "{}_{}".format(subfolder, filename)), title='Documentation for {}'.format(filename))

        mdFile.new_paragraph("**This page is auto-generated. Do not edit.**")

        if 'label' in content:
            mdFile.new_header(level=1, title="Overview")
            mdFile.new_paragraph(content['label'])
            filelist[subfolder].append((filename, content['label']))
        else:
            filelist[subfolder].append((filename, ""))

        if 'doc' in content:
            mdFile.new_header(level=1, title="Introduction")
            mdFile.new_paragraph(content['doc'])

        mdFile.new_header(level=1, title="Inputs")
        input_docs = ["Name", "Label", "Description", "Type", "Secondary Files"]
        column_length = len(input_docs)
        for (input_name, definitions) in content['inputs'].items():
            try:
                definitions = defaultdict(lambda: "", definitions)
            except:
                type = definitions
                definitions = defaultdict(lambda: "")
                definitions['type'] = type
            input_docs.extend([input_name, definitions['label'], definitions['doc'], str(definitions['type']), str(definitions['secondaryFiles'])])
        mdFile.new_table(columns=column_length, rows=int(len(input_docs)/column_length), text=input_docs, text_align="left")

        mdFile.new_header(level=1, title="Outputs")
        output_docs = ["Name", "Label", "Description", "Type", "Secondary Files"]
        column_length = len(output_docs)
        for (output_name, definitions) in content['outputs'].items():
            definitions = defaultdict(lambda: "", definitions)
            output_docs.extend([output_name, definitions['label'], definitions['doc'], str(definitions['type']), str(definitions['secondaryFiles'])])
        mdFile.new_table(columns=column_length, rows=int(len(output_docs)/column_length), text=output_docs, text_align="left")

        mdFile.create_md_file()

for (subfolder, files) in filelist.items():
    mdFile = MdUtils(file_name=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", subfolder), title='List of {} CWLs'.format(subfolder))

    mdFile.new_paragraph("**This list is auto-generated. Do not edit.**")
    mdFile.new_paragraph()

    cwl_list = ["CWL", "Description"]
    for (filename, description) in files:
        documentation_filename = "{}_{}".format(subfolder, filename.replace(".md", ""))
        documentation_filepath = os.path.join("https://github.com/genome/analysis-workflows/wiki/", documentation_filename)
        cwl_list.extend(["[{}]({})".format(filename, documentation_filepath), description])
    mdFile.new_table(columns=2, rows=int(len(cwl_list)/2), text=cwl_list, text_align="left")

    mdFile.create_md_file()
