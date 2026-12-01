#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <sys/stat.h>
#include <unistd.h>

int main(void)
{
    const char *root = getenv("U1_GAME_ROOT");
    const char *runtime = getenv("U1_GAME_RUNTIME");
    const char *save = getenv("U1_GAME_SAVE");
    const char *audio = getenv("U1_GAME_AUDIO_CARD");
    if (!root || !runtime || !save || !getenv("DOOM_U1_DATA_FD")) {
        fputs("Launch Doom 3 from Fluid Games.\n", stderr);
        return EXIT_FAILURE;
    }

    char file[1024], engine[1024], config[1024], parent[32];
    for (unsigned i = 0; i < 9; ++i) {
        struct stat info;
        int size = snprintf(file, sizeof file, "%s/base/pak%03u.pk4", root, i);
        if (size < 0 || size >= (int)sizeof file || lstat(file, &info) ||
            !S_ISREG(info.st_mode) || !info.st_size) {
            fprintf(stderr, "Doom 3 requires base/pak%03u.pk4 in the USB game folder.\n", i);
            return EXIT_FAILURE;
        }
    }

    int program = snprintf(engine, sizeof engine, "%s/bin/dhewm3-u1-offscreen", runtime);
    int settings = snprintf(config, sizeof config, "%s/alsoft.conf", runtime);
    if (program < 0 || program >= (int)sizeof engine || settings < 0 || settings >= (int)sizeof config)
        return EXIT_FAILURE;
    snprintf(parent, sizeof parent, "%ld", (long)getppid());
    if (setenv("DOOM_U1_PARENT_PID", parent, 1) || setenv("XDG_DATA_HOME", save, 1))
        return EXIT_FAILURE;

    const int sound = audio && *audio;
    if (sound && (setenv("ALSOFT_DRIVERS", "alsa", 1) || setenv("ALSOFT_CONF", config, 1)))
        return EXIT_FAILURE;

    const char loader[] = "/lib/ld-linux-aarch64.so.1";
    char *args[] = {
        (char *)loader, engine, "+set", "fs_basepath", (char *)root,
        "+set", "fs_savepath", (char *)save, "+set", "fs_configpath", (char *)save,
        "+set", "r_multithread", "0", "+set", "image_preload", "0",
        "+set", "image_downSize", "1", "+set", "image_forceDownSize", "1",
        "+set", "image_downSizeLimit", "256",
        "+set", "image_downSizeBump", "1", "+set", "image_downSizeBumpLimit", "128",
        "+set", "image_downSizeSpecular", "1", "+set", "image_downSizeSpecularLimit", "64",
        "+set", "s_noSound", sound ? "0" : "1", "+set", "s_volume_dB", "-20", NULL
    };
    execv(loader, args);
    perror("Doom 3 engine");
    return EXIT_FAILURE;
}
