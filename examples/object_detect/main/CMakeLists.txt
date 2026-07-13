set(src_dirs        ./)

set(include_dirs    ./)

set(requires esp_wifi nvs_flash mqtt esp_netif who_detect_app)

set(detect_component ${DETECT_MODEL} espressif__${DETECT_MODEL})

idf_component_register(SRC_DIRS ${src_dirs} INCLUDE_DIRS ${include_dirs} REQUIRES ${requires})
idf_component_optional_requires(PUBLIC ${detect_component})