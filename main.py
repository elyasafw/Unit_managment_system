import json
import uvicorn
from fastapi import FastAPI, HTTPException, status, Request
from fastapi.responses import JSONResponse 
from logger_config import logger
from utils import i_o as io
from utils import helper as h


app = FastAPI()


@app.exception_handler(FileNotFoundError)
def file_not_found(e: FileNotFoundError, req: Request):
    logger.error("The list of soldiers is empty (File not found)")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "The list of soldiers is empty (File not found)"},
    )


@app.exception_handler(json.JSONDecodeError)
def format_file_error(e: json.JSONDecodeError, req: Request):
    logger.error("The file format is corrupted!")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal server error: corrupted data file."},
    )


@app.exception_handler(PermissionError)
def permission_error(e: PermissionError, req: Request):
    logger.error("No permission to write to the file!")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "detail": "Internal server error: Not enough permissions for write file."
        },
    )


@app.exception_handler(OSError)
def os_system_error(e: OSError, req: Request):
    logger.error(f"Operating system error during file write: {e}")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "detail": "Internal server error: Failed to save data to the server."
        },
    )

@app.get('/soldiers')
def get_all_soldiers():
        logger.info(f"Logging in to receive the list of soldiers")
        soldiers_list = io.read_json()
        logger.info(f"A list of soldiers was received")
        return soldiers_list


@app.get('/soldiers/{id}')
def get_soldier(id: int):
    logger.info(f"Logging in to search soldier ID: {id}")
    soldiers = io.read_json()
    soldier = h.search_soldier(id, soldiers)

    if not soldier:
        logger.warning(f"Soldier ID: {id} not found")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Soldier ID: {id} not found in the system",
        )
    
    logger.info(f"Soldier ID: {id} successfully found")
    return soldier


@app.post('/soldiers')
def add_soldier(soldier: h.NewSoldier):
    logger.info(f"Logging in to add a new soldier, ID: {soldier.id}")
    soldiers = io.read_json()

    if h.ids_mapping(soldier.id, soldiers):
        logger.warning(f"Soldier ID: {soldier.id} Already on the list (duplicate)")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="The soldier is already on the list..."
            )
    
    soldiers.append(soldier.model_dump())

    if io.write_json(soldiers):
        logger.info("The updated file was written successfully")

    logger.info(f"Soldier ID: {soldier.id} Added successfully")
    return {"message": "Soldier added successfully", "id": soldier.id}


@app.put('/soldiers/{id}')
def update_soldier(id: int, update_data: h.UpdateSoldier):
    logger.info(f"Logging in to update soldier ID details: {id}")
    soldiers = io.read_json()

    if not h.ids_mapping(id, soldiers):
        logger.warning(f"Soldier ID: {id} Not in the list")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The soldier is not on the list..."
            )
    
    for soldier in soldiers:
        if soldier["id"] == id:
            soldier.update(update_data.model_dump())
            logger.info(f"Soldier ID: {id} Updated successfully")
            break

    if io.write_json(soldiers):
        logger.info("The updated file was written successfully")

    return {"message": "Soldier Updated successfully", "id" : id}


@app.delete('/soldiers/{id}')
def delete_soldier(id: int):
    logger.info(f"Logging in to delete soldier ID: {id}")
    soldiers = io.read_json()
    soldier_exists = h.ids_mapping(id, soldiers)

    if not soldier_exists:
        logger.warning(f"Soldier ID: {id} Not in the list")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The soldier is not on the list..."
            )
    
    update_soldier_list = [s for s in soldiers if s["id"] != id]
    logger.info(f"Soldier ID: {id} Deleted successfully")

    if io.write_json(update_soldier_list):
        logger.info("The updated file was written successfully")

    return {"message": "Soldier Deleted successfully", "id" : id}



if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)