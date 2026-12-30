// SPDX-License-Identifier: GPL-2.0-or-later
#include <time.h>
#include <kodi/c-api/addon-instance/imagedecoder.h>
#include <kodi/versions.h>

#define PUBLIC __attribute__((visibility("default")))
#define LIMIT 128u

// One instance. Keep the decoded pixels, never the caller's input pointer.
static struct
{
  bool available;
  unsigned width, height;
  uint8_t rgba[LIMIT * LIMIT * 4];
} image = {.available = true};

static bool supports(void* handle, const char* path)
{
  if (handle != &image || !path)
    return false;
  size_t n = 0;
  while (path[n])
    ++n;
  return n > 3 && path[n - 3] == '.' && (path[n - 2] | 32) == 'f' && (path[n - 1] | 32) == 'f';
}

static uint32_t big32(const uint8_t* p)
{
  return ((uint32_t)p[0] << 24) | (p[1] << 16) | (p[2] << 8) | p[3];
}

static bool load(void* handle, const char* mime, const uint8_t* src, size_t size,
                 unsigned* width, unsigned* height)
{
  (void)mime;
  if (handle != &image)
    return false;
  image.width = image.height = 0;
  if (!src || !width || !height || size < 16)
    return false;
  for (unsigned i = 0; i < 8; ++i)
    if (src[i] != (uint8_t)"farbfeld"[i])
      return false;
  unsigned w = big32(src + 8), h = big32(src + 12);
  if (!w || !h || w > LIMIT || h > LIMIT || size != 16 + 8 * w * h)
    return false;
  for (unsigned i = 0; i < 4 * w * h; ++i)
  {
    unsigned v = src[16 + 2 * i] * 256u + src[17 + 2 * i];
    image.rgba[i] = (uint8_t)((v + 128) / 257);
  }
  *width = image.width = w;
  *height = image.height = h;
  return true;
}

static bool decode(void* handle, uint8_t* dst, size_t size, unsigned w, unsigned h,
                   unsigned pitch, ADDON_IMG_FMT fmt)
{
  if (handle != &image || !dst || !w || !h || w != image.width || h != image.height ||
      (fmt != ADDON_IMG_FMT_RGBA8 && fmt != ADDON_IMG_FMT_A8R8G8B8) ||
      pitch < w * 4 || size / pitch < h)
    return false;
  unsigned red = fmt == ADDON_IMG_FMT_RGBA8 ? 0 : 2;
  for (unsigned y = 0; y < h; ++y)
  {
    uint8_t* row = dst + (size_t)y * pitch;
    for (unsigned x = 0; x < w; ++x)
    {
      const uint8_t* p = &image.rgba[4 * (y * w + x)];
      row[4 * x + red] = p[0];
      row[4 * x + 1] = p[1];
      row[4 * x + 2 - red] = p[2];
      row[4 * x + 3] = p[3];
    }
  }
  return true;
}

static ADDON_STATUS create_instance(void* base, KODI_ADDON_INSTANCE_STRUCT* instance)
{
  if (!base || !instance || !instance->info ||
      instance->info->type != ADDON_INSTANCE_IMAGEDECODER || !instance->imagedecoder ||
      !instance->imagedecoder->toAddon || !__atomic_exchange_n(&image.available, false, __ATOMIC_ACQUIRE))
    return ADDON_STATUS_PERMANENT_FAILURE;
  instance->hdl = &image;
  KodiToAddonFuncTable_ImageDecoder* api = instance->imagedecoder->toAddon;
  api->supports_file = supports;
  api->load_image_from_memory = load;
  api->decode = decode;
  return ADDON_STATUS_OK;
}

static void destroy_instance(void* base, KODI_ADDON_INSTANCE_STRUCT* instance)
{
  if (base && instance && instance->hdl == &image)
  {
    instance->hdl = NULL;
    image.width = image.height = 0;
    __atomic_store_n(&image.available, true, __ATOMIC_RELEASE);
  }
}

static void destroy(void* base)
{
  AddonGlobalInterface* global = base;
  if (global)
    global->addonBase = NULL;
}

PUBLIC ADDON_STATUS ADDON_Create(void* opaque)
{
  AddonGlobalInterface* global = opaque;
  if (!global || !global->toAddon)
    return ADDON_STATUS_PERMANENT_FAILURE;
  global->addonBase = global;
  global->toAddon->create_instance = create_instance;
  global->toAddon->destroy_instance = destroy_instance;
  global->toAddon->destroy = destroy;
  return ADDON_STATUS_OK;
}

PUBLIC const char* ADDON_GetTypeVersion(int type)
{
  if (type == ADDON_GLOBAL_MAIN)
    return ADDON_GLOBAL_VERSION_MAIN;
  return type == ADDON_INSTANCE_IMAGEDECODER ? ADDON_INSTANCE_VERSION_IMAGEDECODER : "";
}

PUBLIC const char* ADDON_GetTypeMinVersion(int type)
{
  if (type == ADDON_GLOBAL_MAIN)
    return ADDON_GLOBAL_VERSION_MAIN_MIN;
  return type == ADDON_INSTANCE_IMAGEDECODER ? ADDON_INSTANCE_VERSION_IMAGEDECODER_MIN : "";
}
