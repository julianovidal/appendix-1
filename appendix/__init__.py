import time
from appendix.config import config
from appendix.pandadoc.api.documents import PandaDocDocument


def append_appendix_image(
    content_library_item_id: str,
    document,
    document_id: str,
    appendix_name: str,
    appendix_image_name: str,
    appendix_image_urls: list[str],
):

    document_updated = document.append_content_library_item(
        document_id=document_id,
        content_library_item_id=content_library_item_id,
        pages=[
            {
                "index": 0,
                "name": appendix_name,
            },
        ],
    )
    print(document_updated)
    texts_block_id = document_updated["block_mapping"]["texts"]
    images_block_id = document_updated["block_mapping"]["images"]

    for text_block in texts_block_id:
        text_block_name = text_block["new_name"]
        document.update_document(
            document_id=document_id,
            texts=[{"name": text_block_name, "data": appendix_image_name}],
        )

    for image_block in images_block_id:
        image_block_name = image_block["new_name"]
        document.update_document(
            document_id=document_id,
            images=[{"name": image_block_name, "urls": appendix_image_urls}],
        )


def get_product_row(
    product_index: int,
    product_name: str,
    product_description: str,
    product_interior_color: str,
    product_exterior_color: str,
    product_trim_color: str,
    product_glass_package: str,
    appendix_image_name: str,
):
    return [
        [  ## 1st ROW
            {
                "text": f"**{product_index} - {product_name}**",
                "col_span": 1,
                "row_span": 1,
            },
            {"text": "**Interior Color**", "col_span": 1, "row_span": 1},
            {"text": "**Exterior Color**", "col_span": 1, "row_span": 1},
            {"text": "**Trim Color**", "col_span": 1, "row_span": 1},
            {"text": "**Glass Package**", "col_span": 1, "row_span": 1},
        ],
        [  ## 2nd ROW
            {"text": f"**{appendix_image_name}**"},
            {"text": product_interior_color},
            {"text": product_exterior_color},
            {"text": product_trim_color},
            {"text": product_glass_package},
        ],
        [  ## 3rd ROW - with a col_span of 5
            {
                "text": product_description,
                "col_span": 5,
                "row_span": 1,
            },
            {"text": "", "col_span": 0, "row_span": 0},
            {"text": "", "col_span": 0, "row_span": 0},
            {"text": "", "col_span": 0, "row_span": 0},
            {"text": "", "col_span": 0, "row_span": 0},
        ],
    ]


def create_document():
    document = PandaDocDocument()
    new_document = document.create_document_from_template(
        template_id=config.pandadoc.template_id,
        name="Wallside Sales Document - Appendix",
        recipients=[{"email": "john.doe@example.com", "role": "Client"}],
        folder_uuid=config.pandadoc.folder_uuid,
    )
    print(new_document)

    document_ready = False
    while not document_ready:
        print("Waiting for document to be ready, checking status...")
        document_status = document.get_document_status(new_document["id"])
        print(document_status)
        document_ready = document_status["status"] == "document.draft"
        time.sleep(1)

    print("Document is ready, updating document...")
    update_document_table(
        document, new_document["id"], append_product_appendix_images=True
    )


def update_document_table(
    document: PandaDocDocument, document_id: str, append_product_appendix_images: bool
):
    product_1_appendix_image_name = "IMG-APPENDIX-1"
    product_1 = get_product_row(
        product_index=1,
        product_name="Double Hung",
        product_description="Obscure (if chosen): Yes; Tempered (if chosen): Yes; Grids (if chosen): Yes; Screen: Full Flex; Sills (if chosen): White Marble; Installation Type Extension Jambs",
        product_interior_color="White",
        product_exterior_color="White",
        product_trim_color="White",
        product_glass_package="Premium",
        appendix_image_name=product_1_appendix_image_name,
    )

    product_2_appendix_image_name = "IMG-APPENDIX-2"
    product_2 = get_product_row(
        product_index=2,
        product_name="Picture Window",
        product_description="Obscure (if chosen): Yes; Tempered (if chosen): Yes; Grids (if chosen): Yes; Screen: Full Flex; Sills (if chosen): White Marble; Installation Type Extension Jambs",
        product_interior_color="White",
        product_exterior_color="White",
        product_trim_color="White",
        product_glass_package="Premium",
        appendix_image_name=product_2_appendix_image_name,
    )

    product_3_appendix_image_name = "IMG-APPENDIX-3"
    product_3 = get_product_row(
        product_index=3,
        product_name="Double Slider",
        product_description="Obscure (if chosen): Yes; Tempered (if chosen): Yes; Grids (if chosen): Yes; Screen: Full Flex; Sills (if chosen): White Marble; Installation Type Extension Jambs",
        product_interior_color="White",
        product_exterior_color="White",
        product_trim_color="White",
        product_glass_package="Premium",
        appendix_image_name=product_3_appendix_image_name,
    )

    document_updated = document.update_document(
        document_id=document_id,
        texts=[{"name": "room_name", "data": "**LIVING ROOM**"}],
        tables=[
            {
                "name": "table_of_products",
                "data": {
                    "sections": [
                        {
                            "header": [
                                {"text": ""},
                                {"text": ""},
                                {"text": ""},
                                {"text": ""},
                                {"text": ""},
                            ],
                            "rows": [
                                *product_1,
                                *product_2,
                                *product_3,
                            ],
                        }
                    ]
                },
            },
        ],
    )
    print(document_updated)

    if append_product_appendix_images:
        print("Appending product appendix images...")
        append_appendix_image(
            content_library_item_id=config.pandadoc.content_library_item_id,
            document=document,
            document_id=document_id,
            appendix_name="Appendix-01",
            appendix_image_name=f"**{product_1_appendix_image_name}**",
            appendix_image_urls=[
                "https://images.squarespace-cdn.com/content/v1/58a33fd9725e252227fdb4ce/1495593649649-38LL98PFR8Q4QEILN1BI/DoubleHungLEFT_0003_Layer-1.png?format=750w"
            ],
        )

        append_appendix_image(
            content_library_item_id=config.pandadoc.content_library_item_id,
            document=document,
            document_id=document_id,
            appendix_name="Appendix-02",
            appendix_image_name=f"**{product_2_appendix_image_name}**",
            appendix_image_urls=[
                "https://images.squarespace-cdn.com/content/v1/58a33fd9725e252227fdb4ce/1496256681257-WS5OD2CXDVYIFUKQ0OWB/PICTURE_0000_Layer-3.png?format=750w"
            ],
        )

        append_appendix_image(
            content_library_item_id=config.pandadoc.content_library_item_id,
            document=document,
            document_id=document_id,
            appendix_name="Appendix-03",
            appendix_image_name=f"**{product_3_appendix_image_name}**",
            appendix_image_urls=[
                "https://images.squarespace-cdn.com/content/v1/58a33fd9725e252227fdb4ce/1496244901928-XJBJOYBIE08XXSMUE23K/SLIDERleft_0000_Layer-2.png?format=750w"
            ],
        )
