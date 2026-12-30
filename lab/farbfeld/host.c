// SPDX-License-Identifier: GPL-2.0-or-later
#include <assert.h>
#include <dlfcn.h>
#include <stdio.h>
#include <string.h>
#include <time.h>
#include <kodi/c-api/addon-instance/imagedecoder.h>
#include <kodi/versions.h>

int main(int argc, char** argv)
{
  assert(argc == 2);
  for (int pass = 0; pass < 2; ++pass)
  {
    void* lib = dlopen(argv[1], RTLD_NOW | RTLD_LOCAL);
    assert(lib);
    const char* (*version)(int) = dlsym(lib, "ADDON_GetTypeVersion");
    const char* (*minimum)(int) = dlsym(lib, "ADDON_GetTypeMinVersion");
    ADDON_STATUS (*create)(void*) = dlsym(lib, "ADDON_Create");
    assert(version && minimum && create);
    assert(!strcmp(version(ADDON_GLOBAL_MAIN), "2.0.4"));
    assert(!strcmp(minimum(ADDON_GLOBAL_MAIN), "2.0.3"));
    assert(!strcmp(version(ADDON_INSTANCE_IMAGEDECODER), "3.1.0"));
    assert(!strcmp(minimum(ADDON_INSTANCE_IMAGEDECODER), "3.1.0"));
    assert(!*version(ADDON_INSTANCE_PVR) && !*minimum(ADDON_INSTANCE_PVR));
    KodiToAddonFuncTable_Addon api = {0};
    KodiToAddonFuncTable_ImageDecoder calls = {0};
    AddonInstance_ImageDecoder decoder = {.toAddon = &calls};
    KODI_ADDON_INSTANCE_INFO info = {.type = ADDON_INSTANCE_PVR};
    KODI_ADDON_INSTANCE_STRUCT instance = {.info = &info, .imagedecoder = &decoder};
    AddonGlobalInterface global = {.firstKodiInstance = &instance, .toAddon = &api};
    assert(create(NULL) != ADDON_STATUS_OK && create(&global) == ADDON_STATUS_OK);
    assert(api.create_instance(global.addonBase, &instance) != ADDON_STATUS_OK);
    info.type = ADDON_INSTANCE_IMAGEDECODER;
    for (int i = 0; i < 2; ++i)
    {
      assert(api.create_instance(global.addonBase, &instance) == ADDON_STATUS_OK);
      assert(api.create_instance(global.addonBase, &instance) != ADDON_STATUS_OK);
      void* h = instance.hdl;
      assert(calls.supports_file(h, "a.FF") && !calls.supports_file(h, "b.png"));
      uint8_t src[] = {'f','a','r','b','f','e','l','d', 0,0,0,1, 0,0,0,2,
                       255,255,128,0,0,0,255,255, 0,0,0,0,255,255,0,0};
      unsigned w = 0, height = 0;
      uint8_t dst[10] = {0};
      for (size_t n = 0; n < sizeof(src); ++n)
        assert(!calls.load_image_from_memory(h, NULL, src, n, &w, &height));
      assert(calls.load_image_from_memory(h, NULL, src, sizeof(src), &w, &height));
      assert(w == 1 && height == 2);
      src[16] = 0;
      assert(!calls.decode(h, dst, 9, w, height, 5, ADDON_IMG_FMT_RGBA8));
      assert(!calls.decode(h, dst, 10, w, height, 0, ADDON_IMG_FMT_RGBA8));
      assert(!calls.decode(h, dst, 10, w, height, 5, ADDON_IMG_FMT_A8));
      assert(calls.decode(h, dst, 10, w, height, 5, ADDON_IMG_FMT_RGBA8));
      assert(!memcmp(dst, (uint8_t[]){255,128,0,255,0,0,0,255,0,0}, 10));
      assert(calls.decode(h, dst, 10, w, height, 5, ADDON_IMG_FMT_A8R8G8B8));
      assert(!memcmp(dst, (uint8_t[]){0,128,255,255,0,255,0,0,0,0}, 10));
      src[8] = 255;
      assert(!calls.load_image_from_memory(h, NULL, src, sizeof(src), &w, &height));
      assert(!calls.decode(h, dst, 10, w, height, 5, ADDON_IMG_FMT_RGBA8));
      api.destroy_instance(global.addonBase, &instance);
      assert(!instance.hdl);
    }
    api.destroy(global.addonBase);
    assert(!global.addonBase);
    assert(dlclose(lib) == 0);
  }
  puts("PASS: 2 dlopen/dlclose, 4 instances, RGBA/BGRA and refusals");
}
