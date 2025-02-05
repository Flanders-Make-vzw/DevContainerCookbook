# DevContainerCookbook

In this repository we will provide a short example of how to set up a dev container for your project. For a more extensive tutorial check out the following pages:
* Setting up your IDE for DevContainers (Docker & Extension): https://code.visualstudio.com/docs/devcontainers/tutorial
* Creating your first Dev Container: https://code.visualstudio.com/docs/devcontainers/create-dev-container

## Creating your first DevContainer in an existing Project

The following image describes the process of adding your first dev container to an existing project. You start by opening the project and then Adding development container congiguration files (Press F1, then select option: Add Development Container Configuration Files).

![Container-Edit-Loop](images/container-edit-loop.png)

Note that using the option: `F1 > Create New Dev Container` provides more options of using standard images.

Adding extra features:
https://containers.dev/features

## Windows set-up in Flanders Make

There's a couple of ways in which you can run dev-containers. You can run your docker in WSL on windows. You could also use Docker Desktop, and then use WSL as a backend, or use docker itself as the backend for running the containers.

The following set-up has worked for me and was not difficult to set up:
* Install the WSL (v2) Ubuntu on from the windows store
* Install Docker Desktop
* Configure Docker Desktop to use WSL as engine 
* Install the Dev Containers extension in your IDE if required (e.g. in VSCode)

![Docker Desktop Configuration - WSL as Engine](images/docker-settings-wsl-intergration.png)

## Dev Containers in other repositories:

* [Heal Executor Template](https://github.com/Flanders-Make-vzw/heal_executor_template)
   * A C++ repository
   * Uses a docker-compose file pulling a pre-made image with build-dependencies. 
   * Install many extensions in the dev container
   * Uses a postCreateCommand executing a shell script in the container
   * Uses a postStartCommand to source ROS configuration in the terminal
   * Contains a github action workflow to build multi-platform docker images (AMD/ARM)
   * Contains a github action workflow to build the doxygen documentation
   * Publishes the doxygen documentation to Github Pages
* [Heal Service Discovery](https://github.com/Flanders-Make-vzw/heal-service-discovery):
   * A Python repository
   * Uses a python devcontainer built from a default dev container configuration
   * Installs the poetry & sqlite devcontainer features
   * Runs `poetry install` as postCreateCommand and postStartCommand
   * Contains a github action workflow to build the image
* [HEAL Reference Coordinate System (RCS)](https://github.com/Flanders-Make-vzw/HEAL_Frames):
   * A C++ repository
   * DevContainer gets built from a docker file
   * The Dockerfile uses a default C++ devcontainer image and installs some extra required libraries in the image such as nlohmann-json3-dev, libasio-dev and Eigen3. 
   * Contains a github action workflow to build the image
* [Infraflex Control System](https://github.com/Flanders-Make-vzw/infraflex_control_system):
   * A C++ repository
   * The repository github action pipelines to build the build-dependencies image. 
      * Git LFS is used to make sure all dependencies for the image are available in the repository
      * The DevContainer installs and configures Git LFS to pull the images as well
      * The action pipeline then has all required depdencies to create a build-dependencies image
    * The DevContainer uses a docker-compose file which references the build-dependencies image build by the Github Action Pipeline
    * The docker-compose file contains some specific configuration to enable connecting a debugger to the container.


## Gotcha's & Possible Errors

### Building the dev container image fails with 403 - Forbidden network errors on windows.

This can be solved temporarily and permanently. The permanent fix is updating your docker installation to the latest version. This resolves those errors. However, this also requires admin priveleges, if you are short for time, a workaround is temporarily using your mobile hotspot to connect to the internet to build those images, until such time you can update your docker version

### When I open the repository on windows/linux every file is marked as modified

When using devcontainers cross-platform make sure to add a .gitattributes files which specifies how to deal with line-endings in the source files and their conversions between windows / linux. I generally add a `.gitattributes` file with the following content:

```
# specify lineendings
* text=auto
*.sh text eol=lf
*.bat text eol=crlf
*.txt text eol=lf
```

### I use a python development environment, but installing the virtual-env/pipenv/poetry-env I run into permission errors. This works for my colleagues though

This could also be a windows/linux issue. In linux it is possible to place the virtual environment within the project itself. In that case the .env / .venv folder containing your virtual environment is located within the project folder. However, using this approach on windows leads to permission errors.

The fix is to rebuild the environment on its default location outside of the project folder. Then select the correct environment within your VSCode using `F1 > Python: Select Interpereter` and selecting the environment

### I get the error that the devcontainer can't be created, because a container with this name is already in use / already exists.

When you explicitely name your devcontainer using e.g. the `"service": "my-container-name"`, entry in the .devcontainer.json file you are specifying the container by name. On windows I've encountered that the system did not want to open the container again. What I would do is in my Docker Desktop installation to stop that container if it is running and delete the container from Docker Desktop. Then in VSCode you can rebuild the container, which should work.